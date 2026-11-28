"""Direct fixed-weight inference for pinned Qwen Base and cumulative CPT/SFT/DPO adapters."""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import torch
from transformers import AutoTokenizer

from .chat_template import validate_messages
from .checkpoint_info import print_checkpoint_summary
from .checkpoint_manifest import validate_checkpoint
from .model import load_checkpoint, training_dtype


INFERENCE_MODES = {"auto", "completion", "chat"}
STAGE_TO_MODE = {"pretrained": "completion", "cpt": "completion", "sft": "chat", "dpo": "chat"}


# FMg V.6, V.8: identify valid EOS and Qwen assistant end-of-turn token IDs so generation can stop naturally.
def termination_token_ids(tokenizer: Any) -> list[int]:
    """Return both the tokenizer EOS and Qwen3's assistant-turn terminator."""
    values = [getattr(tokenizer, "eos_token_id", None)]
    convert = getattr(tokenizer, "convert_tokens_to_ids", None)
    if callable(convert):
        end_of_turn = convert("<|im_end|>")
        unknown = getattr(tokenizer, "unk_token_id", None)
        if end_of_turn is not None and end_of_turn != unknown:
            values.append(end_of_turn)
    result: list[int] = []
    for value in values:
        if value is not None and int(value) not in result:
            result.append(int(value))
    if not result:
        raise ValueError("Tokenizer exposes no generation termination token")
    return result


# Select CPU or CUDA according to availability and the explicit request; reject unavailable CUDA rather than silently switching devices.
def choose_device(requested: str) -> torch.device:
    """Choose a serving device without changing model state semantics."""

    if requested == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda was requested, but CUDA is not available")
    if requested == "cuda" or (requested == "auto" and torch.cuda.is_available()):
        return torch.device("cuda")
    return torch.device("cpu")


# FMg V.1, V.6: use raw completion for base-like stages and conversational prompting for assistant stages when mode is automatic.
def resolve_inference_mode(requested: str, checkpoint_stage: str) -> str:
    """Resolve explicit/automatic mode without changing checkpoint state."""

    if requested not in INFERENCE_MODES:
        raise ValueError(f"Unknown inference mode {requested!r}; choose auto, completion, or chat")
    if checkpoint_stage not in STAGE_TO_MODE:
        raise ValueError(f"Cannot infer a serving mode for checkpoint stage {checkpoint_stage!r}")
    return STAGE_TO_MODE[checkpoint_stage] if requested == "auto" else requested


# FMg V.8 (direct decoding): format a raw completion prompt or apply the native chat template to structured messages before tokenization.
def format_input(
    tokenizer: Any,
    prompt: str | list[dict[str, str]],
    mode: str,
) -> str:
    """Format only the input surface; generation remains shared by both modes.

    Completion mode deliberately passes raw text through. It does not add BOS,
    user, assistant, or system markers, so a base checkpoint observes the same
    causal-language-model continuation task it learned during pretraining.
    """

    if mode == "completion":
        if isinstance(prompt, list):
            validate_messages(prompt)
            raw_text = "\n".join(message["content"] for message in prompt)
        elif isinstance(prompt, str):
            raw_text = prompt
        else:
            raise ValueError("completion prompt must be text or a message list")
        if not raw_text.strip():
            raise ValueError("completion prompt must not be empty")
        return raw_text
    if mode != "chat":
        raise ValueError(f"Input formatting requires resolved mode chat or completion, got {mode!r}")
    if not isinstance(prompt, list):
        raise ValueError("chat prompt must be a message list")
    validate_messages(prompt)
    return tokenizer.apply_chat_template(
        prompt,
        tokenize=False,
        add_generation_prompt=True,
    )


# FMg V.8 (frozen weights, changing state): construct request-time messages from the system prompt, optional explicit history and current user input; no training or retrieval occurs.
def build_chat_turn(
    system_prompt: str,
    user_text: str,
    *,
    history: list[dict[str, str]] | None = None,
) -> list[dict[str, str]]:
    """Build a fresh chat input, optionally including explicit history.

    Direct inference defaults to independent turns because the small teaching
    checkpoints are primarily post-trained on single-turn examples.  Feeding a
    generated answer back into the next request can make such a checkpoint
    imitate that answer even though the current user message is present.  A
    caller that wants conversational conditioning can opt in by passing
    history; copying the messages here prevents formatting from sharing or
    mutating the session list.
    """

    if not isinstance(system_prompt, str):
        raise ValueError("system prompt must be text")
    if not isinstance(user_text, str) or not user_text.strip():
        raise ValueError("user prompt must be non-empty text")
    messages: list[dict[str, str]] = []
    if system_prompt.strip():
        system_text = system_prompt
        messages.append({"role": "system", "content": system_text})
    if history:
        messages.extend(dict(message) for message in history)
    messages.append({"role": "user", "content": user_text})
    validate_messages(messages)
    return messages


@dataclass(frozen=True)
# FMg V.8: hold the rendered request, tensor inputs and context-budget accounting together so generation can inspect the exact model input.
class PreparedInput:
    rendered_text: str
    model_input_text: str
    encoded: dict[str, torch.Tensor]
    input_tokens: int
    context_limit: int
    input_limit: int
    was_truncated: bool


# FMg V.8: tokenize the formatted request and enforce the model's context budget while reserving capacity for generated tokens.
def prepare_input(
    model: Any,
    tokenizer: Any,
    formatted_prompt: str,
    *,
    max_new_tokens: int,
) -> PreparedInput:
    """Encode once so debugging and generation observe identical token IDs."""

    if not isinstance(formatted_prompt, str) or not formatted_prompt.strip():
        raise ValueError("formatted prompt must be non-empty text")
    context_limit = int(model.config.max_position_embeddings)
    input_limit = max(1, context_limit - max_new_tokens)
    encoded_raw = tokenizer(
        formatted_prompt,
        return_tensors="pt",
        add_special_tokens=False,
    )
    encoded = dict(encoded_raw)
    full_length = int(encoded["input_ids"].shape[1])
    if full_length > input_limit:
        encoded = {
            key: value[:, -input_limit:]
            if isinstance(value, torch.Tensor) and value.ndim >= 2 and value.shape[-1] == full_length
            else value
            for key, value in encoded.items()
        }
    input_ids = encoded["input_ids"][0].detach().cpu().tolist()
    try:
        model_input_text = tokenizer.decode(input_ids, skip_special_tokens=False)
    except TypeError:
        model_input_text = tokenizer.decode(input_ids)
    return PreparedInput(
        rendered_text=formatted_prompt,
        model_input_text=model_input_text,
        encoded=encoded,
        input_tokens=len(input_ids),
        context_limit=context_limit,
        input_limit=input_limit,
        was_truncated=full_length > input_limit,
    )


# FMg V.8 (direct decoding): run fixed-weight autoregressive generation with the chosen decoding parameters and termination criteria; report token and timing statistics.
def generate_text(
    model: Any,
    tokenizer: Any,
    formatted_prompt: str,
    *,
    max_new_tokens: int = 100,
    temperature: float = 0.0,
    repetition_penalty: float = 1.0,
    no_repeat_ngram_size: int = 3,
) -> tuple[str, dict[str, Any]]:
    """Generate from already-formatted text under torch.inference_mode."""

    prepared = prepare_input(
        model,
        tokenizer,
        formatted_prompt,
        max_new_tokens=max_new_tokens,
    )
    device = next(model.parameters()).device
    encoded = {key: value.to(device) for key, value in prepared.encoded.items()}
    if repetition_penalty < 1.0:
        raise ValueError("repetition_penalty must be at least 1.0")
    if no_repeat_ngram_size < 0:
        raise ValueError("no_repeat_ngram_size must be non-negative")
    stop_ids = termination_token_ids(tokenizer)
    generation = {
        "max_new_tokens": max_new_tokens,
        "pad_token_id": tokenizer.pad_token_id,
        "eos_token_id": stop_ids,
        "do_sample": temperature > 0,
    }
    if repetition_penalty > 1.0:
        generation["repetition_penalty"] = repetition_penalty
    if no_repeat_ngram_size > 0:
        generation["no_repeat_ngram_size"] = no_repeat_ngram_size
    if temperature > 0:
        generation["temperature"] = temperature

    model.eval()
    started = time.perf_counter()
    with torch.inference_mode():
        output = model.generate(**encoded, **generation)
    elapsed = time.perf_counter() - started
    new_ids = output[0, encoded["input_ids"].shape[1] :]
    answer = tokenizer.decode(new_ids, skip_special_tokens=True).strip()
    count = int(new_ids.numel())
    stats: dict[str, Any] = {
        "input_tokens": prepared.input_tokens,
        "generated_tokens": count,
        "generation_seconds": elapsed,
        "tokens_per_second": count / elapsed if elapsed else 0.0,
        "max_new_tokens": max_new_tokens,
        "termination_token_ids": stop_ids,
        "no_repeat_ngram_size": no_repeat_ngram_size,
        "ended_with_terminator": bool(new_ids.numel() and int(new_ids[-1]) in stop_ids),
        "ending_token_id": int(new_ids[-1]) if new_ids.numel() and int(new_ids[-1]) in stop_ids else None,
        "ended_with_im_end": bool(new_ids.numel() and int(new_ids[-1]) == getattr(tokenizer, "convert_tokens_to_ids", lambda _t: None)("<|im_end|>")),
        "generated_token_ids": new_ids.detach().cpu().tolist(),
        "context_limit": prepared.context_limit,
        "input_limit": prepared.input_limit,
        "rendered_context_text": prepared.rendered_text,
        "model_input_text": prepared.model_input_text,
        "model_input_ids": prepared.encoded["input_ids"][0].detach().cpu().tolist(),
        "context_was_truncated": prepared.was_truncated,
    }
    return answer, stats


# FMg V.8: format messages, invoke the common generation path and retain request-context information for inspection.
def generate_reply(
    model: Any,
    tokenizer: Any,
    messages: list[dict[str, str]],
    *,
    mode: str = "chat",
    max_new_tokens: int = 100,
    temperature: float = 0.0,
    repetition_penalty: float = 1.0,
    no_repeat_ngram_size: int = 3,
) -> tuple[str, dict[str, Any]]:
    """Backward-compatible shared wrapper for structured prompts.

    Comparison and tests can use one function for both stages; only
    ``format_input`` changes between completion and chat semantics.
    """

    formatted = format_input(tokenizer, messages, mode)
    answer, stats = generate_text(
        model,
        tokenizer,
        formatted,
        max_new_tokens=max_new_tokens,
        temperature=temperature,
        repetition_penalty=repetition_penalty,
        no_repeat_ngram_size=no_repeat_ngram_size,
    )
    stats["context_messages"] = [dict(message) for message in messages]
    return answer, stats


# Display the actual request context and model input for debugging, not internal hidden reasoning.
def print_context_debug(stats: dict[str, Any]) -> None:
    """Print the exact prepared request-time model input, never hidden reasoning."""

    print("Final model input (request context, not chain-of-thought):")
    messages = stats.get("context_messages")
    if messages is not None:
        print("Messages:")
        print(json.dumps(messages, ensure_ascii=False, indent=2))
    print("Rendered input before tokenization:")
    print(stats.get("rendered_context_text", "(no model input; generation was skipped)"))
    print("Actual tokenized input decoded from model input_ids:")
    print(stats.get("model_input_text", "(no model input; generation was skipped)"))
    print(f"Token accounting: input={stats.get('input_tokens', 0)}, generation_limit={stats.get('max_new_tokens', 0)}, context_limit={stats.get('context_limit', 0)}")
    print(f"Token IDs: {stats.get('model_input_ids', [])}")


# FMg V.9: validate and load the requested stage's frozen model and matching tokenizer on the selected device.
def load_for_inference(checkpoint: str | Path, device: str = "auto", *, runtime_validation: bool = False):
    """Load any frozen learned stage and its unchanged tokenizer.

    Base and SFT generation may not behave like a helpful assistant, but making
    those stages runnable is central to observing checkpoint behavior changes.
    """

    manifest = validate_checkpoint(checkpoint, check_context=not runtime_validation)
    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    model = load_checkpoint(checkpoint, trainable=False, dtype=training_dtype(device))
    tokenizer_length = int(getattr(tokenizer, "model_max_length", 0) or 0)
    model_length = int(model.config.max_position_embeddings)
    # Tokenizer metadata can advertise a different maximum length than the
    # backbone's positional range; training and serving impose their own caps.
    if runtime_validation:
        manifest = dict(manifest)
        warnings = list(manifest.get("runtime_warnings", []))
        declared = int(manifest.get("context_length") or 0)
        if declared and declared != model_length:
            warnings.append(f"manifest/model context mismatch: manifest={declared}, model={model_length}")
        if tokenizer_length != model_length:
            warnings.append(f"tokenizer/model context mismatch: tokenizer={tokenizer_length}, model={model_length}")
        manifest["runtime_warnings"] = warnings
    model.to(choose_device(device))
    model.eval()
    return model, tokenizer, manifest


# Apply terminal color to the speaker label while leaving message content untouched.
def colored_label(label: str, color: str, enabled: bool) -> str:
    """Color the speaker label only; prompt and generated answer stay unstyled."""
    text = f"{label} > "
    return f"\033[{color}m{text}\033[0m" if enabled else text


# Expose checkpoint, device, prompt format, decoding budget and interactive chat options.
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run fixed-weight inference from any sampleLLM conceptual checkpoint"
    )
    parser.add_argument("--checkpoint", default="checkpoints/03_dpo")
    parser.add_argument(
        "--mode",
        choices=sorted(INFERENCE_MODES),
        default="auto",
        help="auto: pretrained/CPT completion; SFT/DPO chat",
    )
    parser.add_argument(
        "--system",
        default=("You are an accurate geography assistant. Answer directly in no more than two concise sentences. "
                 "Do not repeat phrases. If humor is requested, give one brief, relevant joke."),
    )
    parser.add_argument("--no-color", action="store_true", help="disable terminal speaker colors")
    parser.add_argument("--prompt", help="Generate once instead of opening the interactive loop")
    parser.add_argument("--show-context-text", action="store_true")
    parser.add_argument("--max-new-tokens", type=int, default=100)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--repetition-penalty", type=float, default=1.0,
                        help="optional repetition penalty; 1.0 disables it")
    # Earlier full-checkpoint smoke tests showed exact sentence loops, so a
    # conservative trigram guard is enabled; pass 0 to restore unconstrained decoding.
    parser.add_argument("--no-repeat-ngram-size", type=int, default=3,
                        help="block repeated n-grams; use 0 to disable (default: 3)")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    return parser


# FMg V.8: load one frozen checkpoint and run a single request or interactive local generation loop; weights remain unchanged.
def main() -> None:
    args = build_parser().parse_args()
    use_color = not args.no_color and "NO_COLOR" not in os.environ and sys.stdout.isatty()
    if use_color and os.name == "nt":
        # Enable virtual-terminal processing for the classic Windows console.
        os.system("")
    model, tokenizer, manifest = load_for_inference(args.checkpoint, args.device, runtime_validation=True)
    mode = resolve_inference_mode(args.mode, manifest["stage"])
    for warning in manifest.get("runtime_warnings", []):
        print(f"[warning] {warning}")
    print("\nFIXED LEARNED CHECKPOINT + CHANGING REQUEST STATE => INFERENCE")
    print_checkpoint_summary(
        args.checkpoint,
        model,
        heading="INFERENCE CHECKPOINT (WEIGHTS FIXED)",
        manifest=manifest,
        extra={
            "mode": mode,
            "generation settings": (
                f"max_new_tokens={args.max_new_tokens}, "
                f"do_sample={args.temperature > 0}, temperature={args.temperature}"
            ),
            "optimizer": "none",
            "gradient_updates": "none",
        },
    )
    # Execute one user request in raw completion or chat mode and print the generated response; retain history only when requested.
    def answer(user_text: str) -> None:
        if mode == "completion":
            # Raw continuation intentionally has no chat roles. Each prompt is
            # an ordinary causal-LM continuation request.
            formatted = format_input(tokenizer, user_text, mode)
            reply, stats = generate_text(
                model,
                tokenizer,
                formatted,
                max_new_tokens=args.max_new_tokens,
                temperature=args.temperature,
                repetition_penalty=args.repetition_penalty,
                no_repeat_ngram_size=args.no_repeat_ngram_size,
            )
            prefix = "Completion"
        else:
            messages = build_chat_turn(args.system, user_text)
            reply, stats = generate_reply(model, tokenizer, messages, mode=mode,
                                          max_new_tokens=args.max_new_tokens,
                                          temperature=args.temperature,
                                          repetition_penalty=args.repetition_penalty,
                                          no_repeat_ngram_size=args.no_repeat_ngram_size)
            prefix = "Geography bot"
        print(colored_label(prefix, "32", use_color and mode == "chat") + (reply or "(special-token-only output)"))
        print(
            f"[{stats['input_tokens']} input tokens, {stats['generated_tokens']} generated, "
            f"{stats['generation_seconds']:.3f}s, {stats['tokens_per_second']:.1f} token/s]"
        )
        if args.show_context_text:
            print_context_debug(stats)

    if args.prompt:
        answer(args.prompt)
        return
    prompt_label = "Prompt" if mode == "completion" else "User"
    history_note = "independent turns (no session runtime)"
    print(
        f"Mode: {mode} ({history_note}). Type 'exit' or 'quit' to stop. "
        "The model weights remain fixed."
    )
    while True:
        try:
            user_text = input(colored_label(prompt_label, "36", use_color and mode == "chat")).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_text.lower() in {"exit", "quit"}:
            break
        if user_text:
            answer(user_text)


if __name__ == "__main__":
    main()
