import math

import torch

from src.eval_dpo_probe import (
    completion_only_logprob,
    preference_flip,
    raw_preference_margin,
    reference_adjusted_margin,
    summarize_results,
)


class FakeTokenizer:
    eos_token_id = 5

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt):
        return "P"

    def __call__(self, value, **kwargs):
        mapping = {"P": [1, 2], "answer": [3], "reject": [4]}
        ids = mapping[value]
        if kwargs.get("return_tensors") == "pt":
            return {"input_ids": torch.tensor([ids], dtype=torch.long)}
        return {"input_ids": ids}


class FakeModel:
    config = type("Config", (), {"max_position_embeddings": 32})

    def parameters(self):
        yield torch.nn.Parameter(torch.zeros(1))

    def __call__(self, input_ids, attention_mask):
        logits = torch.zeros((1, input_ids.shape[1], 6))
        # The first position predicts the prompt's second token.  It must not
        # contribute to the completion-only score.
        logits[0, 0, 2] = 99.0
        logits[0, 1, 3] = 2.0
        logits[0, 2, 5] = 2.0
        return type("Output", (), {"logits": logits})()


def messages(text: str) -> list[dict[str, str]]:
    return [{"role": "assistant", "content": text}]


def test_completion_only_logprob_excludes_prompt_tokens() -> None:
    score = completion_only_logprob(
        FakeModel(),
        FakeTokenizer(),
        [{"role": "user", "content": "question"}],
        messages("answer"),
    )
    expected_one_token = math.log(math.exp(2.0) / (math.exp(2.0) + 5.0))
    assert score["token_count"] == 2
    assert abs(score["logprob"] - (2 * expected_one_token)) < 1e-6


def test_margin_calculations() -> None:
    assert raw_preference_margin(-2.0, -3.5) == 1.5
    assert reference_adjusted_margin(4.0, 1.0, 2.5, 1.5) == 2.0


def test_preference_flip_classification() -> None:
    assert preference_flip(-0.1, 0.2) == "rejected_to_chosen"
    assert preference_flip(0.1, -0.2) == "chosen_to_rejected"
    assert preference_flip(0.1, 0.2) is None


def test_summary_counts() -> None:
    def item(reference_margin: float, dpo_margin: float, adjusted: float, flip: str | None) -> dict:
        return {
            "reference": {"raw_preference_margin": reference_margin, "chosen_preferred": reference_margin > 0},
            "dpo": {"raw_preference_margin": dpo_margin, "chosen_preferred": dpo_margin > 0},
            "reference_adjusted_margin": adjusted,
            "preference_flip": flip,
        }

    summary = summarize_results([
        item(-1.0, 1.0, 2.0, "rejected_to_chosen"),
        item(1.0, 2.0, 1.0, None),
        item(1.0, -1.0, -2.0, "chosen_to_rejected"),
    ])
    assert summary["reference"]["chosen_preferred_count"] == 2
    assert summary["dpo"]["chosen_preferred_count"] == 2
    assert summary["rejected_to_chosen_flips"] == 1
    assert summary["chosen_to_rejected_flips"] == 1
    assert summary["mean_reference_adjusted_margin"] == 1 / 3
