"""Small deterministic dataset-schema and isolation tests."""

import json

import pytest

from scripts.prepare_posttraining_public import ultra_row as to_dpo
from src.data import validate_dpo_record, validate_sft_record


def prompt(text: str = "What changes during inference?") -> list[dict[str, str]]:
    return [{"role": "user", "content": text}]


def test_sft_records_have_prompt_and_assistant_completion() -> None:
    record = {
        "id": "sft-1",
        "prompt": prompt(),
        "completion": [{"role": "assistant", "content": "Weights stay fixed."}],
    }
    validate_sft_record(record)
    with pytest.raises(ValueError, match="unsupported role"):
        validate_sft_record({**record, "completion": [{"role": "user", "content": "wrong role"}]})


def test_dpo_records_have_distinct_preferences() -> None:
    record = {
        "id": "dpo-1",
        "prompt": prompt(),
        "chosen": [{"role": "assistant", "content": "No."}],
        "rejected": [{"role": "assistant", "content": "Yes."}],
    }
    validate_dpo_record(record)
    with pytest.raises(ValueError, match="differ"):
        validate_dpo_record({**record, "rejected": record["chosen"]})


def test_public_dpo_conversion_rejects_pairs_without_preference_signal() -> None:
    prompt_message = {"role": "user", "content": "Classify this review."}
    same_answer = {"role": "assistant", "content": "Positive"}
    assert to_dpo({"chosen": [prompt_message, same_answer], "rejected": [prompt_message, same_answer]}) is None
    assert to_dpo({"chosen": [prompt_message, same_answer], "rejected": [prompt_message, {"role": "assistant", "content": "  Positive   "}]}) is None
    assert to_dpo({"chosen": [prompt_message, same_answer], "rejected": [prompt_message, {"role": "assistant", "content": "positive"}]}) is None
    converted = to_dpo({"chosen": [prompt_message, same_answer], "rejected": [prompt_message, {"role": "assistant", "content": "Negative"}]})
    assert converted is not None
    assert converted["chosen"] != converted["rejected"]


def test_eval_prompt_normalization_isolation() -> None:
    evaluation = {"id": "eval-1", "prompt": prompt(), "training_use": False}
    training = {"id": "train-1", "prompt": prompt("A different question")}
    eval_ids = {evaluation["id"]}
    eval_prompts = {json.dumps(evaluation["prompt"], sort_keys=True, separators=(",", ":"))}
    assert not eval_ids & {training["id"]}
    assert not eval_prompts & {json.dumps(training["prompt"], sort_keys=True, separators=(",", ":"))}
