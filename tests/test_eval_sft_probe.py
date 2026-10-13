import torch

from src.eval_sft_probe import (
    build_prototypes,
    classify_generation,
    evaluate_rows,
    first_divergence,
    next_token_diagnostic,
    summarize_results,
)


def row(identifier: str, prompt: str, answer: str) -> dict:
    return {
        "id": identifier,
        "prompt": [{"role": "user", "content": prompt}],
        "completion": [{"role": "assistant", "content": answer}],
    }


class FakeTokenizer:
    eos_token_id = 0
    pad_token_id = 0
    truncation_side = "right"

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt):
        assert tokenize is False
        return "|".join(message["content"] for message in messages) + ("|assistant" if add_generation_prompt else "")

    def __call__(self, value, **kwargs):
        if isinstance(value, str):
            ids = [ord(character) % 50 + 1 for character in value]
        else:
            ids = []
        if kwargs.get("return_tensors") == "pt":
            return {"input_ids": torch.tensor([ids], dtype=torch.long), "attention_mask": torch.ones((1, len(ids)), dtype=torch.long)}
        return {"input_ids": ids}

    def decode(self, ids, **kwargs):
        return "".join(chr((int(identifier) - 1) % 50 + 65) for identifier in ids)


def test_fresh_context_per_example() -> None:
    rows = [row("concept-01-1", "first", "alpha"), row("concept-02-1", "second", "beta")]
    tokenizer = FakeTokenizer()
    seen = []

    def fake_generate(model, tokenizer, formatted):
        seen.append(formatted)
        return "alpha", [48]

    results = evaluate_rows(
        object(),
        tokenizer,
        rows,
        build_prototypes(rows),
        generate_fn=fake_generate,
        diagnostic_fn=lambda *args: {"stub": True},
    )
    assert len(results) == 2
    assert seen == ["first|assistant", "second|assistant"]
    assert "first" not in seen[1]


def test_prototype_matching_and_classification() -> None:
    prototypes = build_prototypes([row("concept-01-1", "one", "alpha answer"), row("concept-02-1", "two", "beta answer")])
    assert classify_generation("alpha answer", "alpha answer", prototypes)["classification"] == "CORRECT_PROTOTYPE"
    assert classify_generation("alpha answer", "beta answer", prototypes)["classification"] == "WRONG_PROTOTYPE"
    assert classify_generation("alpha answer", "unrelated words", prototypes)["classification"] == "OTHER"


def test_first_divergence_detection() -> None:
    assert first_divergence([1, 2, 3], [1, 2, 3, 0], eos_token_id=0) is None
    assert first_divergence([1, 2, 3], [1, 9, 3]) == 1
    assert first_divergence([1, 2, 3], [1]) == 1


def test_top_token_probability_extraction() -> None:
    class Parameter:
        device = torch.device("cpu")

    class Model:
        config = type("Config", (), {"max_position_embeddings": 32})

        def parameters(self):
            yield Parameter()

        def __call__(self, **kwargs):
            logits = torch.tensor([[[0.0, 4.0, 2.0, 1.0]]])
            return type("Output", (), {"logits": logits})()

    tokenizer = FakeTokenizer()
    result = next_token_diagnostic(Model(), tokenizer, "prompt", [1, 2], [3, 2], 0)
    assert len(result["top_candidates"]) == 4
    assert result["expected_next_token"]["id"] == 1
    assert result["expected_next_token"]["rank"] == 1
    assert result["generated_next_token"]["id"] == 3
    assert result["generated_next_token"]["probability"] < result["expected_next_token"]["probability"]


def test_summary_counts() -> None:
    results = [
        {"normalized_exact_match": True, "classification": "CORRECT_PROTOTYPE", "first_divergence_token_position": None},
        {"normalized_exact_match": False, "classification": "WRONG_PROTOTYPE", "first_divergence_token_position": 2},
        {"normalized_exact_match": False, "classification": "OTHER", "first_divergence_token_position": 0},
    ]
    summary = summarize_results(results)
    assert summary["rows"] == 3
    assert summary["normalized_exact_matches"] == 1
    assert summary["correct_prototype_selections"] == 1
    assert summary["wrong_prototype_selections"] == 1
    assert summary["other_or_corrupted_generations"] == 1
    assert summary["mean_first_divergence_position"] == 1.0
