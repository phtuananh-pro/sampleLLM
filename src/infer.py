"""Fixed-weight inference from any learned checkpoint stage.

Pretraining checkpoints are raw continuation models. SFT and DPO checkpoints
use the repository's explicit chat template. Inference changes conversation
state, token IDs, activations, the KV cache, and the generated prefix; it does
not create an optimizer or update learned weights.
"""

from __future__ import annotations

import argparse
import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import torch
from transformers import AutoTokenizer

from .chat_template import validate_messages
from .checkpoint_info import print_checkpoint_summary
from .checkpoint_manifest import validate_checkpoint
from .model import load_checkpoint
from .runtime_core import HISTORY_MODES, bound_history, select_history


INFERENCE_MODES = {"auto", "completion", "chat"}
STAGE_TO_MODE = {"pretraining": "completion", "sft": "chat", "dpo": "chat"}


def choose_device(requested: str) -> torch.device:
    """Choose a serving device without changing model state semantics."""

    if requested == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda was requested, but CUDA is not available")
    if requested == "cuda" or (requested == "auto" and torch.cuda.is_available()):
        return torch.device("cuda")
    return torch.device("cpu")


def resolve_inference_mode(requested: str, checkpoint_stage: str) -> str:
    """Resolve explicit/automatic mode without changing checkpoint state."""

    if requested not in INFERENCE_MODES:
        raise ValueError(f"Unknown inference mode {requested!r}; choose auto, completion, or chat")
    if checkpoint_stage not in STAGE_TO_MODE:
        raise ValueError(f"Cannot infer a serving mode for checkpoint stage {checkpoint_stage!r}")
    return STAGE_TO_MODE[checkpoint_stage] if requested == "auto" else requested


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


def build_chat_turn(
    system_prompt: str,
    user_text: str,
    *,
    history: list[dict[str, str]] | None = None,
    topic_context: str = "",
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
        if topic_context.strip():
            system_text += (
                "\n\nRecent user topic context (previous assistant answers are excluded):\n"
                + topic_context.strip()
            )
        messages.append({"role": "system", "content": system_text})
    if history:
        messages.extend(dict(message) for message in history)
    messages.append({"role": "user", "content": user_text})
    validate_messages(messages)
    return messages


@dataclass(frozen=True)
class PreparedInput:
    rendered_text: str
    model_input_text: str
    encoded: dict[str, torch.Tensor]
    input_tokens: int
    context_limit: int
    input_limit: int
    was_truncated: bool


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


def generate_text(
    model: Any,
    tokenizer: Any,
    formatted_prompt: str,
    *,
    max_new_tokens: int = 100,
    temperature: float = 0.0,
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
    generation = {
        "max_new_tokens": max_new_tokens,
        "pad_token_id": tokenizer.pad_token_id,
        "eos_token_id": tokenizer.eos_token_id,
        "do_sample": temperature > 0,
    }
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
        "context_limit": prepared.context_limit,
        "input_limit": prepared.input_limit,
        "rendered_context_text": prepared.rendered_text,
        "model_input_text": prepared.model_input_text,
        "model_input_ids": prepared.encoded["input_ids"][0].detach().cpu().tolist(),
        "context_was_truncated": prepared.was_truncated,
    }
    return answer, stats


def generate_reply(
    model: Any,
    tokenizer: Any,
    messages: list[dict[str, str]],
    *,
    mode: str = "chat",
    max_new_tokens: int = 100,
    temperature: float = 0.0,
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
    )
    stats["context_messages"] = [dict(message) for message in messages]
    return answer, stats


def print_context_debug(stats: dict[str, Any]) -> None:
    """Print the exact prepared request-time model input, never hidden reasoning."""

    synthesis = stats.get("synthesis")
    if isinstance(synthesis, dict) and synthesis.get("rendered_context_text"):
        print("Synthesis pass:")
        print_context_debug(synthesis)
        print("Final answer pass:")
    print("Final model input (request context, not chain-of-thought):")
    messages = stats.get("context_messages")
    if messages is not None:
        print("Messages:")
        print(json.dumps(messages, ensure_ascii=False, indent=2))
    print("Rendered input before tokenization:")
    print(stats.get("rendered_context_text", "(no model input; generation was skipped)"))
    print("Actual tokenized input decoded from model input_ids:")
    print(stats.get("model_input_text", "(no model input; generation was skipped)"))
    report = stats.get("context", {})
    context_limit = report.get("context_limit", stats.get("context_limit", 0))
    input_tokens = stats.get("input_tokens", report.get("input_tokens", 0))
    reserve = report.get("reserved_generation_tokens", stats.get("max_new_tokens", 0))
    remaining = max(0, int(context_limit or 0) - int(input_tokens or 0) - int(reserve or 0))
    print(
        "Token accounting: "
        f"context_limit={context_limit} input_tokens={input_tokens} "
        f"reserved_generation_tokens={reserve} remaining_capacity={remaining}"
    )
    if report:
        print(
            "Breakdown: "
            f"instruction={report.get('instruction_tokens', 0)} "
            f"conversation={report.get('conversation_tokens', 0)} "
            f"user_context={report.get('topic_context_tokens', 0)} "
            f"question={report.get('question_tokens', 0)} "
            f"source_text={report.get('source_text_tokens', 0)} "
            f"serialized_evidence={report.get('serialized_evidence_tokens', 0)} "
            f"workspace={report.get('workspace_tokens', 0)}"
        )
    print(f"Token IDs: {stats.get('model_input_ids', [])}")


def load_for_inference(checkpoint: str | Path, device: str = "auto", *, runtime_validation: bool = False):
    """Load any frozen learned stage and its unchanged tokenizer.

    Base and SFT generation may not behave like a helpful assistant, but making
    those stages runnable is central to observing checkpoint behavior changes.
    """

    manifest = validate_checkpoint(checkpoint, check_context=not runtime_validation)
    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    model = load_checkpoint(checkpoint, trainable=False)
    tokenizer_length = int(getattr(tokenizer, "model_max_length", 0) or 0)
    model_length = int(model.config.max_position_embeddings)
    if tokenizer_length != model_length and not runtime_validation:
        raise ValueError(
            f"Tokenizer/model context mismatch at {checkpoint}: tokenizer={tokenizer_length}, model={model_length}"
        )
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run fixed-weight inference from any sampleLLM conceptual checkpoint"
    )
    parser.add_argument("--checkpoint", default="checkpoints/03_dpo")
    parser.add_argument(
        "--mode",
        choices=sorted(INFERENCE_MODES),
        default="auto",
        help="auto resolves pretraining->completion and sft/dpo->chat",
    )
    parser.add_argument("--system", default="You are a concise educational assistant.")
    parser.add_argument("--prompt", help="Generate once instead of opening the interactive loop")
    parser.add_argument(
        "--history-mode",
        choices=sorted(HISTORY_MODES),
        default="none",
        help="none (default), user-context without assistant replies, or full conversation history",
    )
    parser.add_argument(
        "--conversation",
        action="store_true",
        help="deprecated compatibility alias for --history-mode full",
    )
    parser.add_argument("--show-context-text", action="store_true")
    parser.add_argument("--max-new-tokens", type=int, default=100)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    model, tokenizer, manifest = load_for_inference(args.checkpoint, args.device, runtime_validation=True)
    mode = resolve_inference_mode(args.mode, manifest["stage"])
    if args.conversation and args.history_mode != "none":
        raise ValueError("--conversation cannot be combined with --history-mode")
    history_mode = "full" if args.conversation else args.history_mode
    if mode == "completion":
        history_mode = "none"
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
    history: list[dict[str, str]] = []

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
            )
            prefix = "Completion"
        else:
            history_view = select_history(history, history_mode)
            messages = build_chat_turn(
                args.system,
                user_text,
                history=history_view.model_history,
                topic_context=history_view.topic_context,
            )
            reply, stats = generate_reply(
                model,
                tokenizer,
                messages,
                mode=mode,
                max_new_tokens=args.max_new_tokens,
                temperature=args.temperature,
            )
            if history_mode != "none":
                history.extend(
                    [
                        {"role": "user", "content": user_text},
                        {"role": "assistant", "content": reply or "(special-token-only output)"},
                    ]
                )
                history[:] = bound_history(history)
            prefix = "Assistant"
        print(f"{prefix} > {reply or '(special-token-only output)'}")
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
    history_note = f"history_mode={history_mode}" if mode == "chat" else "independent turns"
    print(
        f"Mode: {mode} ({history_note}). Type 'exit' or 'quit' to stop. "
        "The model weights remain fixed."
    )
    while True:
        try:
            user_text = input(f"{prompt_label} > ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_text.lower() in {"exit", "quit"}:
            break
        if user_text:
            answer(user_text)


if __name__ == "__main__":
    main()
