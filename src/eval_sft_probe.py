"""Deterministic, model-based diagnostics for the guide-only SFT probe.

This evaluator deliberately keeps every example independent: each prompt is
serialized with the checkpoint tokenizer, generated greedily, and discarded
before the next example.  It is a diagnostic, not a benchmark or a judge.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
from collections import Counter
from pathlib import Path
from typing import Any, Callable, Iterable

import torch

from .chat_template import validate_messages
from .data import load_jsonl, validate_sft_record
from .infer import format_input, load_for_inference

MAX_NEW_TOKENS = 100
TOP_TOKEN_COUNT = 5
PROTOTYPE_SIMILARITY_THRESHOLD = 0.35
_WORD_RE = re.compile(r"\w+|[^\w\s]", re.UNICODE)


def completion_text(row: dict[str, Any]) -> str:
    """Return the assistant text in a validated SFT completion."""

    validate_sft_record(row)
    return "\n".join(message["content"] for message in row["completion"]).strip()


def normalize_tokens(text: str) -> list[str]:
    return [token.casefold() for token in _WORD_RE.findall(text or "")]


def normalize_text(text: str) -> str:
    return " ".join(normalize_tokens(text))


def prototype_label(row: dict[str, Any]) -> str:
    """Use the stable concept prefix in the supplied probe IDs as a label."""

    identifier = str(row.get("id", "unknown"))
    return identifier.rsplit("-", 1)[0]


def build_prototypes(train_rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Build unique canonical answers in first-seen deterministic order."""

    prototypes: list[dict[str, Any]] = []
    by_answer: dict[str, dict[str, Any]] = {}
    for row in train_rows:
        answer = completion_text(row)
        normalized = normalize_text(answer)
        if normalized not in by_answer:
            item = {
                "label": prototype_label(row),
                "answer": answer,
                "normalized_answer": normalized,
                "source_example_id": row.get("id"),
            }
            by_answer[normalized] = item
            prototypes.append(item)
    if not prototypes:
        raise ValueError("train dataset contains no canonical assistant answers")
    return prototypes


def sequence_similarity(left: str, right: str) -> float:
    """Return deterministic normalized token-sequence similarity in [0, 1]."""

    left_tokens = normalize_tokens(left)
    right_tokens = normalize_tokens(right)
    if not left_tokens and not right_tokens:
        return 1.0
    if not left_tokens or not right_tokens:
        return 0.0
    return float(difflib.SequenceMatcher(a=left_tokens, b=right_tokens, autojunk=False).ratio())


def closest_prototype(
    generated: str,
    prototypes: list[dict[str, Any]],
    *,
    threshold: float = PROTOTYPE_SIMILARITY_THRESHOLD,
) -> dict[str, Any]:
    """Find the closest canonical answer, preserving first-seen tie order."""

    if not normalize_tokens(generated):
        return {"label": None, "similarity": 0.0, "classification": "OTHER"}
    scored = [
        (sequence_similarity(generated, prototype["answer"]), index, prototype)
        for index, prototype in enumerate(prototypes)
    ]
    similarity, _, prototype = max(scored, key=lambda item: (item[0], -item[1]))
    if similarity < threshold:
        return {"label": None, "similarity": similarity, "classification": "OTHER"}
    return {"label": prototype["label"], "similarity": similarity, "classification": "PROTOTYPE"}


def classify_generation(
    expected: str,
    generated: str,
    prototypes: list[dict[str, Any]],
    *,
    threshold: float = PROTOTYPE_SIMILARITY_THRESHOLD,
) -> dict[str, Any]:
    expected_normalized = normalize_text(expected)
    expected_prototype = next(
        (prototype["label"] for prototype in prototypes if prototype["normalized_answer"] == expected_normalized),
        None,
    )
    predicted = closest_prototype(generated, prototypes, threshold=threshold)
    if predicted["label"] is None:
        classification = "OTHER"
    elif predicted["label"] == expected_prototype:
        classification = "CORRECT_PROTOTYPE"
    else:
        classification = "WRONG_PROTOTYPE"
    return {
        "expected_prototype": expected_prototype,
        "predicted_prototype": predicted["label"],
        "prototype_similarity": predicted["similarity"],
        "classification": classification,
    }


def first_divergence(expected_ids: list[int], generated_ids: list[int], *, eos_token_id: int | None = None) -> int | None:
    """Return the zero-based first content-token divergence, or ``None``."""

    generated = list(generated_ids)
    if eos_token_id is not None and eos_token_id in generated:
        generated = generated[: generated.index(eos_token_id)]
    for position, (expected, actual) in enumerate(zip(expected_ids, generated)):
        if expected != actual:
            return position
    if len(expected_ids) != len(generated):
        return min(len(expected_ids), len(generated))
    return None


def _token_text(tokenizer: Any, token_id: int | None) -> str | None:
    if token_id is None:
        return None
    return tokenizer.decode([int(token_id)], skip_special_tokens=False)


def _token_entry(tokenizer: Any, token_id: int | None, probability: float | None, rank: int | None) -> dict[str, Any]:
    return {
        "id": int(token_id) if token_id is not None else None,
        "text": _token_text(tokenizer, token_id),
        "probability": float(probability) if probability is not None else None,
        "rank": int(rank) if rank is not None else None,
    }


def next_token_diagnostic(
    model: Any,
    tokenizer: Any,
    formatted_prompt: str,
    expected_ids: list[int],
    generated_ids: list[int],
    divergence: int,
) -> dict[str, Any]:
    """Inspect logits after the correct target prefix at the divergence."""

    prompt_encoded = tokenizer(formatted_prompt, add_special_tokens=False, return_tensors="pt")
    prompt_ids = prompt_encoded["input_ids"][0]
    prefix = torch.tensor(expected_ids[:divergence], dtype=torch.long)
    input_ids = torch.cat((prompt_ids, prefix), dim=0)
    context_limit = int(model.config.max_position_embeddings)
    input_ids = input_ids[-context_limit:]
    attention_mask = torch.ones_like(input_ids)
    device = next(model.parameters()).device
    with torch.inference_mode():
        output = model(
            input_ids=input_ids.unsqueeze(0).to(device),
            attention_mask=attention_mask.unsqueeze(0).to(device),
        )
    probabilities = torch.softmax(output.logits[0, -1].float(), dim=-1)
    values, indices = torch.topk(probabilities, k=min(TOP_TOKEN_COUNT, probabilities.numel()))
    top_candidates = []
    ranks: dict[int, int] = {}
    for rank, (value, index) in enumerate(zip(values.tolist(), indices.tolist()), start=1):
        ranks[int(index)] = rank
        top_candidates.append(_token_entry(tokenizer, int(index), float(value), rank))

    expected_token_id = expected_ids[divergence] if divergence < len(expected_ids) else tokenizer.eos_token_id
    generated_token_id = generated_ids[divergence] if divergence < len(generated_ids) else None
    expected_probability = float(probabilities[int(expected_token_id)].item()) if expected_token_id is not None else None
    generated_probability = float(probabilities[int(generated_token_id)].item()) if generated_token_id is not None else None
    return {
        "position": divergence,
        "top_candidates": top_candidates,
        "expected_next_token": _token_entry(
            tokenizer,
            expected_token_id,
            expected_probability,
            ranks.get(int(expected_token_id)) if expected_token_id is not None else None,
        ),
        "generated_next_token": _token_entry(
            tokenizer,
            generated_token_id,
            generated_probability,
            ranks.get(int(generated_token_id)) if generated_token_id is not None else None,
        ),
        "probability_margin_expected_minus_generated": (
            expected_probability - generated_probability
            if expected_probability is not None and generated_probability is not None
            else None
        ),
    }


def generate_greedy(model: Any, tokenizer: Any, formatted_prompt: str) -> tuple[str, list[int]]:
    """Generate one independent answer with the fixed probe settings."""

    context_limit = int(model.config.max_position_embeddings)
    input_limit = max(1, context_limit - MAX_NEW_TOKENS)
    previous_side = getattr(tokenizer, "truncation_side", "right")
    tokenizer.truncation_side = "left"
    try:
        encoded = tokenizer(
            formatted_prompt,
            return_tensors="pt",
            add_special_tokens=False,
            truncation=True,
            max_length=input_limit,
        )
    finally:
        tokenizer.truncation_side = previous_side
    device = next(model.parameters()).device
    encoded = {key: value.to(device) for key, value in encoded.items()}
    model.eval()
    with torch.inference_mode():
        output = model.generate(
            **encoded,
            max_new_tokens=MAX_NEW_TOKENS,
            do_sample=False,
            temperature=0.0,
            pad_token_id=tokenizer.pad_token_id,
            eos_token_id=tokenizer.eos_token_id,
        )
    generated_ids = output[0, encoded["input_ids"].shape[1] :].detach().cpu().tolist()
    if tokenizer.eos_token_id is not None and tokenizer.eos_token_id in generated_ids:
        generated_ids = generated_ids[: generated_ids.index(tokenizer.eos_token_id)]
    generated = tokenizer.decode(generated_ids, skip_special_tokens=True).strip()
    return generated, generated_ids


def evaluate_rows(
    model: Any,
    tokenizer: Any,
    rows: list[dict[str, Any]],
    prototypes: list[dict[str, Any]],
    *,
    generate_fn: Callable[[Any, Any, str], tuple[str, list[int]]] = generate_greedy,
    diagnostic_fn: Callable[[Any, Any, str, list[int], list[int], int], dict[str, Any]] = next_token_diagnostic,
) -> list[dict[str, Any]]:
    """Evaluate rows independently; no prompt or answer state is shared."""

    results: list[dict[str, Any]] = []
    for row in rows:
        validate_sft_record(row)
        prompt = row["prompt"]
        expected = completion_text(row)
        formatted_prompt = format_input(tokenizer, prompt, "chat")
        generated, generated_ids = generate_fn(model, tokenizer, formatted_prompt)
        expected_ids = tokenizer(expected, add_special_tokens=False)["input_ids"]
        divergence = first_divergence(expected_ids, generated_ids, eos_token_id=tokenizer.eos_token_id)
        classification = classify_generation(expected, generated, prototypes)
        diagnostic = (
            diagnostic_fn(model, tokenizer, formatted_prompt, expected_ids, generated_ids, divergence)
            if divergence is not None
            else None
        )
        results.append(
            {
                "id": row.get("id"),
                "prompt": prompt,
                "expected_completion": expected,
                "generated_completion": generated,
                "normalized_exact_match": normalize_text(expected) == normalize_text(generated),
                "first_divergence_token_position": divergence,
                **classification,
                "next_token_diagnostic": diagnostic,
            }
        )
    return results


def summarize_results(results: list[dict[str, Any]]) -> dict[str, Any]:
    divergences = [
        result["first_divergence_token_position"]
        for result in results
        if result["first_divergence_token_position"] is not None
    ]
    rows = len(results)
    exact = sum(bool(result["normalized_exact_match"]) for result in results)
    correct = sum(result["classification"] == "CORRECT_PROTOTYPE" for result in results)
    wrong = sum(result["classification"] == "WRONG_PROTOTYPE" for result in results)
    other = sum(result["classification"] == "OTHER" for result in results)
    return {
        "rows": rows,
        "normalized_exact_matches": exact,
        "normalized_exact_match_rate": exact / max(1, rows),
        "correct_prototype_selections": correct,
        "correct_prototype_rate": correct / max(1, rows),
        "wrong_prototype_selections": wrong,
        "other_or_corrupted_generations": other,
        "mean_first_divergence_position": sum(divergences) / len(divergences) if divergences else None,
    }


def confusion_table(results: list[dict[str, Any]]) -> list[dict[str, Any]]:
    counts = Counter(
        (result["expected_prototype"], result["predicted_prototype"])
        for result in results
        if result["classification"] == "WRONG_PROTOTYPE"
    )
    return [
        {"target": target, "predicted": predicted, "count": count}
        for (target, predicted), count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    ]


def _load_probe_rows(path: str | Path) -> list[dict[str, Any]]:
    rows = load_jsonl(path)
    for index, row in enumerate(rows, start=1):
        validate_sft_record(row, f"{path}:{index}")
    return rows


def build_report(
    checkpoint: str | Path,
    train_rows: list[dict[str, Any]],
    validation_rows: list[dict[str, Any]],
    train_results: list[dict[str, Any]],
    validation_results: list[dict[str, Any]],
    prototypes: list[dict[str, Any]],
) -> dict[str, Any]:
    return {
        "checkpoint": str(checkpoint),
        "generation": {"do_sample": False, "temperature": 0.0, "max_new_tokens": MAX_NEW_TOKENS},
        "fresh_context_per_example": True,
        "prototype_similarity": {
            "metric": "difflib.SequenceMatcher over normalized word/punctuation tokens",
            "other_threshold": PROTOTYPE_SIMILARITY_THRESHOLD,
        },
        "prototype_count": len(prototypes),
        "prototypes": prototypes,
        "train": {"summary": summarize_results(train_results), "confusions": confusion_table(train_results), "rows": train_results},
        "validation": {
            "summary": summarize_results(validation_results),
            "confusions": confusion_table(validation_results),
            "rows": validation_results,
        },
        "input_counts": {"train": len(train_rows), "validation": len(validation_rows)},
    }


def print_summary(report: dict[str, Any]) -> None:
    print("SFT probe evaluation")
    print(f"Checkpoint: {report['checkpoint']}")
    for split in ("train", "validation"):
        summary = report[split]["summary"]
        print(
            f"{split}: {summary['rows']} rows; exact={summary['normalized_exact_matches']} "
            f"({summary['normalized_exact_match_rate']:.1%}); correct-prototype="
            f"{summary['correct_prototype_selections']} ({summary['correct_prototype_rate']:.1%}); "
            f"wrong-prototype={summary['wrong_prototype_selections']}; other={summary['other_or_corrupted_generations']}; "
            f"mean-first-divergence={summary['mean_first_divergence_position']}"
        )
        if report[split]["confusions"]:
            print("  confusions: " + ", ".join(
                f"{item['target']} -> {item['predicted']} ({item['count']})"
                for item in report[split]["confusions"][:5]
            ))
        margins = [
            row["next_token_diagnostic"]
            for row in report[split]["rows"]
            if row["next_token_diagnostic"] is not None
        ][:3]
        for margin in margins:
            expected = margin["expected_next_token"]
            generated = margin["generated_next_token"]
            print(
                f"  margin@{margin['position']}: expected={expected['text']!r} "
                f"p={expected['probability']:.4g} rank={expected['rank']}; "
                f"generated={generated['text']!r} p={generated['probability'] if generated['probability'] is not None else 'n/a'} "
                f"rank={generated['rank']}; delta={margin['probability_margin_expected_minus_generated']}"
            )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Evaluate the guide-only SFT probe")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--train-data", required=True)
    parser.add_argument("--validation-data", required=True)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--output", default="reports/sft_probe_eval.json")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    model, tokenizer, _ = load_for_inference(args.checkpoint, args.device)
    train_rows = _load_probe_rows(args.train_data)
    validation_rows = _load_probe_rows(args.validation_data)
    prototypes = build_prototypes(train_rows)
    train_results = evaluate_rows(model, tokenizer, train_rows, prototypes)
    validation_results = evaluate_rows(model, tokenizer, validation_rows, prototypes)
    report = build_report(
        args.checkpoint,
        train_rows,
        validation_rows,
        train_results,
        validation_results,
        prototypes,
    )
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print_summary(report)
    print(f"Machine-readable report: {destination}")


if __name__ == "__main__":
    main()
