"""Preference-probability diagnostics for the clean DPO probe.

This evaluator never generates text.  It scores only the chosen and rejected
completion tokens, excluding prompt-token log probabilities, under the SFT
reference and DPO policy checkpoints.
"""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path
from typing import Any, Iterable

import torch

from .chat_template import validate_messages
from .checkpoint_manifest import assert_same_tokenizer
from .data import load_jsonl, validate_dpo_record
from .infer import format_input, load_for_inference


# Extract the assistant text from a validated structured completion for readable preference reports.
def completion_text(messages: list[dict[str, str]]) -> str:
    validate_messages(messages, allowed_roles={"assistant"})
    return "\n".join(message["content"] for message in messages).strip()


# Encode text without adding another layer of special tokens.
def _token_ids(tokenizer: Any, text: str) -> list[int]:
    return list(tokenizer(text, add_special_tokens=False)["input_ids"])


# FMg V.6 (DPO): sum causal log probabilities over completion tokens conditioned on the prompt, excluding prompt tokens from the preference score.
def completion_only_logprob(
    model: Any,
    tokenizer: Any,
    prompt: list[dict[str, str]],
    completion: list[dict[str, str]],
) -> dict[str, float | int]:
    """Return the summed log probability of completion tokens only.

    The target includes the assistant answer and one EOS boundary token.  The
    user/system prompt and assistant generation marker provide context but do
    not contribute to the returned score.
    """

    formatted_prompt = format_input(tokenizer, prompt, "chat")
    prompt_ids = _token_ids(tokenizer, formatted_prompt)
    answer = completion_text(completion)
    completion_ids = _token_ids(tokenizer, answer)
    if tokenizer.eos_token_id is not None:
        completion_ids.append(int(tokenizer.eos_token_id))
    if not completion_ids:
        raise ValueError("completion contains no scoreable tokens")
    context_limit = int(model.config.max_position_embeddings)
    if len(prompt_ids) + len(completion_ids) > context_limit:
        prompt_ids = prompt_ids[-(context_limit - len(completion_ids)) :]
    input_ids = torch.tensor([prompt_ids + completion_ids], dtype=torch.long)
    attention_mask = torch.ones_like(input_ids)
    device = next(model.parameters()).device
    with torch.inference_mode():
        output = model(input_ids=input_ids.to(device), attention_mask=attention_mask.to(device))
    log_probs = torch.log_softmax(output.logits[0, :-1].float(), dim=-1)
    start = len(prompt_ids)
    token_scores = [
        float(log_probs[position - 1, token_id].item())
        for position, token_id in enumerate(completion_ids, start=start)
    ]
    return {
        "logprob": float(sum(token_scores)),
        "token_count": len(completion_ids),
        "mean_logprob": float(sum(token_scores) / len(token_scores)),
    }


# FMg V.6: measure the policy's log-probability preference for the chosen over the rejected completion.
def raw_preference_margin(chosen_logprob: float, rejected_logprob: float) -> float:
    return float(chosen_logprob - rejected_logprob)


# FMg V.6 (DPO): subtract the frozen reference policy's preference margin from the adapted policy's margin; this is the relative log-ratio in the DPO objective.
def reference_adjusted_margin(
    dpo_chosen_logprob: float,
    dpo_rejected_logprob: float,
    reference_chosen_logprob: float,
    reference_rejected_logprob: float,
) -> float:
    policy_delta = raw_preference_margin(dpo_chosen_logprob, dpo_rejected_logprob)
    reference_delta = raw_preference_margin(reference_chosen_logprob, reference_rejected_logprob)
    return float(policy_delta - reference_delta)


# FMg V.7: classify a change in the sign of the preferred-answer margin between the reference and DPO models.
def preference_flip(reference_margin: float, dpo_margin: float) -> str | None:
    reference_chosen = reference_margin > 0
    dpo_chosen = dpo_margin > 0
    if not reference_chosen and dpo_chosen:
        return "rejected_to_chosen"
    if reference_chosen and not dpo_chosen:
        return "chosen_to_rejected"
    return None


# Score both candidate completions under the same checkpoint and prompt and record their relative preference.
def _score_checkpoint(
    model: Any,
    tokenizer: Any,
    prompt: list[dict[str, str]],
    chosen: list[dict[str, str]],
    rejected: list[dict[str, str]],
) -> dict[str, Any]:
    chosen_score = completion_only_logprob(model, tokenizer, prompt, chosen)
    rejected_score = completion_only_logprob(model, tokenizer, prompt, rejected)
    return {
        "chosen_logprob": chosen_score["logprob"],
        "rejected_logprob": rejected_score["logprob"],
        "raw_preference_margin": raw_preference_margin(
            float(chosen_score["logprob"]), float(rejected_score["logprob"])
        ),
        "chosen_preferred": float(chosen_score["logprob"]) > float(rejected_score["logprob"]),
        "chosen_token_count": chosen_score["token_count"],
        "rejected_token_count": rejected_score["token_count"],
    }


# FMg V.6-V.7: measure reference and DPO log-probabilities on each pair, deriving relative margins and preference changes without updating weights.
def evaluate_rows(
    reference_model: Any,
    dpo_model: Any,
    tokenizer: Any,
    rows: Iterable[dict[str, Any]],
    beta: float,
) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for row in rows:
        validate_dpo_record(row)
        reference = _score_checkpoint(
            reference_model, tokenizer, row["prompt"], row["chosen"], row["rejected"]
        )
        dpo = _score_checkpoint(
            dpo_model, tokenizer, row["prompt"], row["chosen"], row["rejected"]
        )
        adjusted = reference_adjusted_margin(
            float(dpo["chosen_logprob"]),
            float(dpo["rejected_logprob"]),
            float(reference["chosen_logprob"]),
            float(reference["rejected_logprob"]),
        )
        results.append(
            {
                "id": row.get("id"),
                "prompt": row["prompt"],
                "chosen": completion_text(row["chosen"]),
                "rejected": completion_text(row["rejected"]),
                "reference": reference,
                "dpo": dpo,
                "policy_delta": dpo["raw_preference_margin"],
                "reference_delta": reference["raw_preference_margin"],
                "reference_adjusted_margin": adjusted,
                "beta_reference_adjusted_margin": beta * adjusted,
                "preference_flip": preference_flip(
                    float(reference["raw_preference_margin"]),
                    float(dpo["raw_preference_margin"]),
                ),
            }
        )
    return results


# Aggregate chosen-answer preference rates and margin statistics for one checkpoint.
def _checkpoint_summary(results: list[dict[str, Any]], checkpoint_key: str) -> dict[str, Any]:
    margins = [float(row[checkpoint_key]["raw_preference_margin"]) for row in results]
    preferred = sum(bool(row[checkpoint_key]["chosen_preferred"]) for row in results)
    return {
        "rows": len(results),
        "chosen_preferred_count": preferred,
        "chosen_preferred_rate": preferred / max(1, len(results)),
        "mean_raw_preference_margin": sum(margins) / max(1, len(margins)),
        "median_raw_preference_margin": statistics.median(margins) if margins else None,
    }


# FMg V.7: summarize preference shifts and regressions alongside reference-adjusted margins; these do not establish factual correctness.
def summarize_results(results: list[dict[str, Any]]) -> dict[str, Any]:
    rejected_to_chosen = sum(row["preference_flip"] == "rejected_to_chosen" for row in results)
    chosen_to_rejected = sum(row["preference_flip"] == "chosen_to_rejected" for row in results)
    adjusted = [float(row["reference_adjusted_margin"]) for row in results]
    reference = _checkpoint_summary(results, "reference")
    dpo = _checkpoint_summary(results, "dpo")
    return {
        "reference": reference,
        "dpo": dpo,
        # Explicit aliases make the two checkpoint summaries easy to consume
        # without requiring a caller to guess which nested object is primary.
        "reference_chosen_preferred_count": reference["chosen_preferred_count"],
        "reference_chosen_preferred_rate": reference["chosen_preferred_rate"],
        "dpo_chosen_preferred_count": dpo["chosen_preferred_count"],
        "dpo_chosen_preferred_rate": dpo["chosen_preferred_rate"],
        "mean_reference_adjusted_margin": sum(adjusted) / max(1, len(adjusted)),
        "rejected_to_chosen_flips": rejected_to_chosen,
        "chosen_to_rejected_flips": chosen_to_rejected,
    }


# Select concrete validation examples illustrating preference improvements, strengthened preferences and regressions.
def representative_examples(results: list[dict[str, Any]]) -> dict[str, dict[str, Any] | None]:
    """Return one representative validation row for each requested outcome."""

    examples: dict[str, dict[str, Any] | None] = {
        "sft_preferred_rejected_dpo_preferred_chosen": None,
        "sft_preferred_chosen_dpo_strengthened": None,
        "dpo_regressed_chosen_to_rejected": None,
    }
    for row in results:
        reference_margin = float(row["reference"]["raw_preference_margin"])
        dpo_margin = float(row["dpo"]["raw_preference_margin"])
        if reference_margin <= 0 < dpo_margin and examples["sft_preferred_rejected_dpo_preferred_chosen"] is None:
            examples["sft_preferred_rejected_dpo_preferred_chosen"] = row
        elif reference_margin > 0 and dpo_margin > reference_margin and examples["sft_preferred_chosen_dpo_strengthened"] is None:
            examples["sft_preferred_chosen_dpo_strengthened"] = row
        elif reference_margin > 0 >= dpo_margin and examples["dpo_regressed_chosen_to_rejected"] is None:
            examples["dpo_regressed_chosen_to_rejected"] = row
    return examples


# Read and validate preference records before scoring.
def _load_rows(path: str | Path) -> list[dict[str, Any]]:
    rows = load_jsonl(path)
    for index, row in enumerate(rows, start=1):
        validate_dpo_record(row, f"{path}:{index}")
    return rows


# Combine training and validation measurements, checkpoint identity and beta into a structured preference report.
def build_report(
    reference_checkpoint: str | Path,
    dpo_checkpoint: str | Path,
    train_results: list[dict[str, Any]],
    validation_results: list[dict[str, Any]],
    beta: float,
) -> dict[str, Any]:
    return {
        "reference_checkpoint": str(reference_checkpoint),
        "dpo_checkpoint": str(dpo_checkpoint),
        "scoring": {
            "completion_only": True,
            "prompt_logprobs_excluded": True,
            "score_includes_eos": True,
            "beta": beta,
        },
        "train": {"summary": summarize_results(train_results), "rows": train_results},
        "validation": {
            "summary": summarize_results(validation_results),
            "representative_examples": representative_examples(validation_results),
            "rows": validation_results,
        },
    }


# Print compact preference statistics for the training and validation splits.
def print_summary(report: dict[str, Any]) -> None:
    print("DPO probe evaluation")
    print(f"Reference checkpoint: {report['reference_checkpoint']}")
    print(f"DPO checkpoint: {report['dpo_checkpoint']}")
    for split in ("train", "validation"):
        summary = report[split]["summary"]
        reference = summary["reference"]
        dpo = summary["dpo"]
        print(
            f"{split}: {summary['reference']['rows']} rows; "
            f"SFT chosen-preferred={reference['chosen_preferred_count']} ({reference['chosen_preferred_rate']:.1%}), "
            f"DPO chosen-preferred={dpo['chosen_preferred_count']} ({dpo['chosen_preferred_rate']:.1%}); "
            f"mean margins SFT={reference['mean_raw_preference_margin']:.3f}, "
            f"DPO={dpo['mean_raw_preference_margin']:.3f}, "
            f"adjusted={summary['mean_reference_adjusted_margin']:.3f}; "
            f"flips rejected->chosen={summary['rejected_to_chosen_flips']}, "
            f"chosen->rejected={summary['chosen_to_rejected_flips']}"
        )
    examples = report["validation"]["representative_examples"]
    for label, row in examples.items():
        if row is not None:
            print(
                f"validation {label}: {row['id']} "
                f"SFT margin={row['reference']['raw_preference_margin']:.3f}, "
                f"DPO margin={row['dpo']['raw_preference_margin']:.3f}"
            )


# Expose reference/adapter checkpoints, pair datasets, device and preference-scoring options.
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Evaluate preference probabilities for the clean DPO probe")
    parser.add_argument("--reference-checkpoint", required=True)
    parser.add_argument("--dpo-checkpoint", required=True)
    parser.add_argument("--train-data", required=True)
    parser.add_argument("--validation-data", required=True)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--output", default="reports/dpo_probe_eval.json")
    return parser


# FMg V.7: load frozen reference and DPO models with matching tokenizers, evaluate their preference distributions, and save diagnostic results.
def main() -> None:
    args = build_parser().parse_args()
    reference_model, reference_tokenizer, reference_manifest = load_for_inference(
        args.reference_checkpoint, args.device
    )
    dpo_model, dpo_tokenizer, dpo_manifest = load_for_inference(args.dpo_checkpoint, args.device)
    assert_same_tokenizer(args.reference_checkpoint, args.dpo_checkpoint)
    if reference_manifest["stage"] != "sft":
        raise ValueError(f"Reference checkpoint must be SFT, got {reference_manifest['stage']}")
    if dpo_manifest["stage"] != "dpo":
        raise ValueError(f"DPO checkpoint must be DPO, got {dpo_manifest['stage']}")
    beta = dpo_manifest.get("training_arguments", {}).get("beta")
    if beta is None:
        raise ValueError("DPO checkpoint manifest does not contain training_arguments.beta")
    train_rows = _load_rows(args.train_data)
    validation_rows = _load_rows(args.validation_data)
    train_results = evaluate_rows(reference_model, dpo_model, reference_tokenizer, train_rows, float(beta))
    validation_results = evaluate_rows(reference_model, dpo_model, reference_tokenizer, validation_rows, float(beta))
    report = build_report(
        args.reference_checkpoint,
        args.dpo_checkpoint,
        train_results,
        validation_results,
        float(beta),
    )
    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print_summary(report)
    print(f"Machine-readable report: {destination}")


if __name__ == "__main__":
    main()
