from types import SimpleNamespace

import pytest

from src.infer_with_retrieval import (
    INSUFFICIENT_EVIDENCE_RESPONSE,
    _print_turn,
    answer_with_retrieval,
)
from src.retrieval import RetrievalResult, SelectedChunk


class WordTokenizer:
    model_max_length = 64

    def __call__(self, text, add_special_tokens=False):
        return {"input_ids": text.split()}

    def apply_chat_template(self, messages, tokenize=True, add_generation_prompt=False):
        text = " ".join(message["content"] for message in messages)
        if add_generation_prompt:
            text += " assistant"
        return text.split() if tokenize else text


class GenerationSpy:
    def __init__(self):
        self.config = SimpleNamespace(max_position_embeddings=64)
        self.generate_calls = 0

    def generate(self, **kwargs):
        self.generate_calls += 1
        raise AssertionError("generation must not run for insufficient evidence")


class FixedRetriever:
    def __init__(self, result):
        self.result = result

    def retrieve(self, *args, **kwargs):
        return self.result


def unrelated_result() -> RetrievalResult:
    chunk = SelectedChunk(
        rank=1,
        chunk_id="guide-checkpoint",
        part_title="Part V",
        chapter_title="Checkpoints",
        section_heading="Checkpoint State",
        heading_path=("Part V", "Checkpoints", "Checkpoint State"),
        score=3.0,
        token_count=6,
        text="A checkpoint stores learned model parameter state.",
        source_hash="hash",
        reason="weak body match",
    )
    return RetrievalResult(
        original_query="weather Paris",
        normalized_query="weather paris",
        expanded_terms=(),
        candidate_count=1,
        selected_chunks=(chunk,),
        selected_token_count=6,
        evidence_budget=32,
        remaining_evidence_budget=26,
        sufficiency_status="uncertain",
        retrieval_attempts=1,
        guide_hash="hash",
        index_version="test",
        debug_candidates=({"body_score": 3.0},),
    )


@pytest.mark.parametrize("reasoning_mode", ["direct", "synthesize"])
def test_insufficient_evidence_skips_every_generation_pass(reasoning_mode: str) -> None:
    model = GenerationSpy()
    answer, stats, retrieval = answer_with_retrieval(
        model,
        WordTokenizer(),
        FixedRetriever(unrelated_result()),
        "What is the weather in Paris?",
        mode="chat",
        reasoning_mode=reasoning_mode,
        max_new_tokens=8,
    )

    assert answer == INSUFFICIENT_EVIDENCE_RESPONSE
    assert retrieval.sufficiency_status == "insufficient"
    assert stats["generation_skipped"] is True
    assert stats["generated_tokens"] == 0
    assert model.generate_calls == 0


def test_exact_context_dump_is_controlled_by_flag(capsys) -> None:
    retrieval = unrelated_result()
    stats = {
        "context": {"context_limit": 64, "reserved_generation_tokens": 8},
        "input_tokens": 0,
        "generated_tokens": 0,
        "generation_seconds": 0.0,
        "tokens_per_second": 0.0,
    }
    common = {
        "mode": "chat",
        "stage": "dpo",
        "show_sources": False,
        "show_evidence": False,
        "show_debug": False,
    }

    _print_turn("weather?", "insufficient", stats, retrieval, show_context_text=False, **common)
    assert "Final model input" not in capsys.readouterr().out

    _print_turn("weather?", "insufficient", stats, retrieval, show_context_text=True, **common)
    assert "Final model input" in capsys.readouterr().out
