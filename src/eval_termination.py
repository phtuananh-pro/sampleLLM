"""Evaluate assistant-turn termination on a held-out SFT validation split."""
from __future__ import annotations

import argparse
import json
import statistics
from collections.abc import Mapping
from datetime import datetime
from pathlib import Path
from typing import Any

import torch
from trl.trainer.sft_trainer import DataCollatorForLanguageModeling as TRLDataCollator

from .checkpoint_manifest import validate_checkpoint
from .data import load_sft_dataset
from .infer import termination_token_ids
from .model import load_checkpoint, training_dtype


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Measure Qwen3 SFT assistant-turn termination without training")
    parser.add_argument("--checkpoint", required=True, help="existing SFT adapter checkpoint")
    parser.add_argument("--validation-data", default="data/sft/validation.jsonl")
    parser.add_argument("--device", choices=("auto", "cuda", "cpu"), default="auto")
    parser.add_argument("--max-new-tokens", type=int, default=128)
    parser.add_argument("--max-examples", type=int, help="optional validation subset for a quick diagnostic")
    parser.add_argument("--output", help="Markdown report path; defaults to a timestamped file under reports/")
    return parser


def _ids(result: Any) -> list[int]:
    value = result["input_ids"] if isinstance(result, Mapping) or hasattr(result, "keys") else result
    if hasattr(value, "tolist"):
        value = value.tolist()
    if value and isinstance(value[0], list):
        value = value[0]
    return [int(token) for token in value]


def _encode(tokenizer: Any, messages: list[dict[str, str]], *, add_generation_prompt: bool) -> list[int]:
    return _ids(tokenizer.apply_chat_template(
        messages, tokenize=True, add_generation_prompt=add_generation_prompt,
    ))


def evaluate(checkpoint: str | Path, validation_data: str | Path, *, device: str = "auto",
             max_new_tokens: int = 128, max_examples: int | None = None) -> dict[str, Any]:
    if max_new_tokens < 1:
        raise ValueError("--max-new-tokens must be positive")
    manifest = validate_checkpoint(checkpoint)
    if manifest["stage"] != "sft":
        raise ValueError(f"Termination evaluation requires an SFT checkpoint, got {manifest['stage']}")
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    model = load_checkpoint(checkpoint, trainable=False, dtype=training_dtype(device))
    use_cuda = device == "cuda" or (device == "auto" and torch.cuda.is_available())
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("--device cuda was requested, but CUDA is unavailable")
    model.to("cuda" if use_cuda else "cpu")
    model.eval()
    rows = load_sft_dataset(validation_data, max_examples)
    eot_id = tokenizer.convert_tokens_to_ids("<|im_end|>")
    if eot_id is None or eot_id == getattr(tokenizer, "unk_token_id", None):
        raise ValueError("Checkpoint tokenizer does not expose <|im_end|>")
    stop_ids = termination_token_ids(tokenizer)
    model_context = int(model.config.max_position_embeddings)
    context = int(manifest.get("training_arguments", {}).get("context_length") or model_context)
    if max_new_tokens >= model_context:
        raise ValueError("--max-new-tokens must be smaller than the model context limit")

    # Use the same TRL 1.14.1 causal-LM collator as SFTTrainer. The prompt
    # mask below mirrors SFTTrainer's prompt-completion preprocessing, while
    # this collator pads labels with -100 exactly as in training.
    collator = TRLDataCollator(pad_token_id=tokenizer.pad_token_id)
    supervision = {"examples": len(rows), "contains_supervised_im_end": 0,
                   "masked_or_missing_im_end": 0, "truncated_before_im_end": 0}
    for index, row in enumerate(rows):
        prompt_ids = _encode(tokenizer, row["prompt"], add_generation_prompt=True)
        complete_ids = _encode(tokenizer, row["prompt"] + row["completion"], add_generation_prompt=False)
        if complete_ids[:len(prompt_ids)] != prompt_ids:
            raise ValueError(f"Validation example {index + 1}: prompt tokens are not a prefix of prompt+completion")
        # Mirror TRL SFTTrainer's prompt-completion preprocessing: the prompt
        # gets a zero completion mask; answer IDs get ones; right truncation is
        # then applied before labels are sent to the standard TRL collator.
        completion_mask = [0] * len(prompt_ids) + [1] * (len(complete_ids) - len(prompt_ids))
        input_ids = complete_ids[:context]
        completion_mask = completion_mask[:context]
        labels = [token if mask else -100 for token, mask in zip(input_ids, completion_mask)]
        item = {"input_ids": input_ids, "labels": labels}
        batch = collator([item])
        labels = batch["labels"].reshape(-1).tolist()
        ids = batch["input_ids"].reshape(-1).tolist()
        if int(eot_id) in labels:
            supervision["contains_supervised_im_end"] += 1
        else:
            supervision["masked_or_missing_im_end"] += 1
        if len(complete_ids) > context and (not complete_ids[:context] or int(eot_id) not in complete_ids[:context]):
            supervision["truncated_before_im_end"] += 1
        # Assert that the collator output is a causal LM batch and inspect the
        # actual labels, rather than inferring supervision from source strings.
        if not ids or len(ids) != len(labels):
            raise RuntimeError(f"TRL collator returned malformed labels for validation example {index + 1}")
    total = supervision["examples"] or 1
    supervision["percent_contains_supervised_im_end"] = 100 * supervision["contains_supervised_im_end"] / total
    supervision["percent_masked_or_missing_im_end"] = 100 * supervision["masked_or_missing_im_end"] / total
    supervision["percent_truncated_before_im_end"] = 100 * supervision["truncated_before_im_end"] / total

    teacher_rows = []
    generation_rows = []
    for index, row in enumerate(rows):
        full_ids = _encode(tokenizer, row["prompt"] + row["completion"], add_generation_prompt=False)
        # The complete sequence ends with the template's assistant EOT. Use the
        # preceding logit to score its probability under teacher forcing.
        if len(full_ids) > context:
            full_ids = full_ids[:context]
        if len(full_ids) >= 2 and full_ids[-1] == int(eot_id):
            inputs = torch.tensor([full_ids[:-1]], dtype=torch.long, device=model.device)
            with torch.inference_mode():
                logits = model(input_ids=inputs).logits[0, -1].float()
                probabilities = torch.softmax(logits, dim=-1)
            probability = float(probabilities[int(eot_id)].item())
            top_id = int(torch.argmax(probabilities).item())
            teacher_rows.append({"probability": probability, "top1_is_im_end": top_id == int(eot_id)})

        prompt_ids = _encode(tokenizer, row["prompt"], add_generation_prompt=True)
        if len(prompt_ids) > model_context - max_new_tokens:
            prompt_ids = prompt_ids[-max(1, model_context - max_new_tokens):]
        input_ids = torch.tensor([prompt_ids], dtype=torch.long, device=model.device)
        attention_mask = torch.ones_like(input_ids)
        with torch.inference_mode():
            output = model.generate(
                input_ids=input_ids, attention_mask=attention_mask,
                max_new_tokens=max_new_tokens, eos_token_id=stop_ids,
                pad_token_id=tokenizer.pad_token_id, do_sample=False,
                num_beams=1, min_new_tokens=0, length_penalty=1.0,
                early_stopping=False, use_cache=True,
                repetition_penalty=1.0, no_repeat_ngram_size=0,
            )
        new_ids = output[0, input_ids.shape[1]:].detach().cpu().tolist()
        ended = bool(new_ids and int(new_ids[-1]) in stop_ids)
        ended_with_im_end = bool(new_ids and int(new_ids[-1]) == int(eot_id))
        content_ids = new_ids[:-1] if ended else new_ids
        decoded = tokenizer.decode(content_ids, skip_special_tokens=True).strip()
        premature = ended_with_im_end and not decoded
        exhausted = not ended and len(new_ids) >= max_new_tokens
        try:
            answer = tokenizer.decode(new_ids, skip_special_tokens=True).strip()
        except Exception:
            answer = ""
        generation_rows.append({
            "id": row.get("id", f"validation-{index + 1}"),
            "prompt": row["prompt"], "reference": row["completion"], "generated": answer,
            "generated_tokens": len(new_ids), "ended_with_terminator": ended,
            "ended_with_im_end": ended_with_im_end,
            "ended_with_other_stop": ended and not ended_with_im_end,
            "premature_termination": premature, "max_token_exhaustion": exhausted,
        })

    probabilities = [item["probability"] for item in teacher_rows]
    top1 = sum(item["top1_is_im_end"] for item in teacher_rows)
    lengths = [row["generated_tokens"] for row in generation_rows]
    n = len(generation_rows) or 1
    return {
        "checkpoint": str(checkpoint), "stage": manifest["stage"],
        "validation_data": str(validation_data), "examples": len(rows),
        "generation_settings": {"max_new_tokens": max_new_tokens, "do_sample": False,
                                 "repetition_penalty": 1.0, "no_repeat_ngram_size": 0,
                                 "num_beams": 1, "min_new_tokens": 0,
                                 "length_penalty": 1.0, "early_stopping": False,
                                 "use_cache": True, "pad_token_id": tokenizer.pad_token_id,
                                 "termination_token_ids": stop_ids, "assistant_end_token": int(eot_id)},
        "supervision": supervision,
        "teacher_forced": {
            "examples_scored": len(teacher_rows),
            "mean_im_end_probability": statistics.mean(probabilities) if probabilities else None,
            "median_im_end_probability": statistics.median(probabilities) if probabilities else None,
            "im_end_top1_accuracy_percent": 100 * top1 / len(teacher_rows) if teacher_rows else None,
        },
        "free_generation": {
            "natural_termination_rate_percent": 100 * sum(r["ended_with_im_end"] for r in generation_rows) / n,
            "other_stop_token_rate_percent": 100 * sum(r["ended_with_other_stop"] for r in generation_rows) / n,
            "premature_termination_rate_percent": 100 * sum(r["premature_termination"] for r in generation_rows) / n,
            "max_token_exhaustion_rate_percent": 100 * sum(r["max_token_exhaustion"] for r in generation_rows) / n,
            "mean_generated_tokens": statistics.mean(lengths) if lengths else None,
            "median_generated_tokens": statistics.median(lengths) if lengths else None,
            "generated_token_counts": lengths,
        },
        "generation_examples": generation_rows,
        "interpretation": "Termination measurements do not establish factual correctness.",
    }


def render_report(result: dict[str, Any]) -> str:
    s = result["supervision"]
    t = result["teacher_forced"]
    g = result["free_generation"]
    lines = [
        "# SFT termination evaluation", "", f"- Checkpoint: `{result['checkpoint']}`",
        f"- Validation data: `{result['validation_data']}`", f"- Examples: {result['examples']}",
        "- Generation settings: `" + json.dumps(result["generation_settings"], ensure_ascii=False) + "`", "",
        "## Supervision diagnostics", "",
        f"- Examples with supervised `<|im_end|>`: {s['contains_supervised_im_end']}/{s['examples']} ({s['percent_contains_supervised_im_end']:.2f}%)",
        f"- Masked or missing `<|im_end|>` target: {s['masked_or_missing_im_end']}/{s['examples']} ({s['percent_masked_or_missing_im_end']:.2f}%)",
        f"- Truncated before `<|im_end|>`: {s['truncated_before_im_end']}/{s['examples']} ({s['percent_truncated_before_im_end']:.2f}%)", "",
        "## Teacher-forced next-token diagnostics", "",
        f"- Examples scored: {t['examples_scored']}", f"- Mean `<|im_end|>` probability: {t['mean_im_end_probability']}",
        f"- Median `<|im_end|>` probability: {t['median_im_end_probability']}",
        f"- `<|im_end|>` top-1 accuracy: {t['im_end_top1_accuracy_percent']}%", "",
        "## Free generation", "",
        f"- Natural terminator rate: {g['natural_termination_rate_percent']:.2f}%",
        f"- Other tokenizer stop-token rate: {g['other_stop_token_rate_percent']:.2f}%",
        f"- Premature terminator rate (terminator before visible answer text): {g['premature_termination_rate_percent']:.2f}%",
        f"- Maximum-token exhaustion rate: {g['max_token_exhaustion_rate_percent']:.2f}%",
        f"- Generated tokens mean / median: {g['mean_generated_tokens']} / {g['median_generated_tokens']}", "",
        "## Generation examples", "",
    ]
    for row in result["generation_examples"]:
        lines += [f"### {row['id']}", "", f"- Prompt: {row['prompt']}", f"- Reference: {row['reference']}",
                  f"- Generated: {row['generated']}",
                  f"- Tokens: {row['generated_tokens']}; terminated={row['ended_with_terminator']}; premature={row['premature_termination']}; exhausted={row['max_token_exhaustion']}", ""]
    lines += [result["interpretation"], ""]
    return "\n".join(lines)


def main() -> None:
    args = build_parser().parse_args()
    result = evaluate(args.checkpoint, args.validation_data, device=args.device,
                      max_new_tokens=args.max_new_tokens, max_examples=args.max_examples)
    report = render_report(result)
    output = Path(args.output) if args.output else Path("reports") / (
        f"termination_eval_{Path(args.checkpoint).name}_{datetime.now().astimezone():%Y-%m-%d_%H-%M-%S_%f}.md"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(report)
    print(report)
    print(f"Termination report: {output}")


if __name__ == "__main__":
    main()
