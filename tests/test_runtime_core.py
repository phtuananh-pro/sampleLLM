from dataclasses import dataclass

import pytest

from src.retrieval import SelectedChunk, evidence_source_map, evidence_text, model_evidence_text
from src.runtime_chat import TracePrinter, strip_ansi
from src.runtime_core import (
    available_evidence_budget,
    build_retrieval_query,
    fit_runtime_context,
    select_history,
)


class FakeTokenizer:
    model_max_length = 48

    def __call__(self, text, add_special_tokens=False):
        return {"input_ids": text.split()}

    def apply_chat_template(self, messages, tokenize=True, add_generation_prompt=False):
        text = " ".join(message["content"] for message in messages)
        if add_generation_prompt:
            text += " assistant"
        return text.split() if tokenize else text


def result(chunk_id: str, text: str, score: float) -> SelectedChunk:
    return SelectedChunk(1, chunk_id, "Guide", "Section", "Section", ("Guide", "Section"), score, len(text.split()), text, "hash", "test")


def test_budget_drops_low_ranked_evidence_and_preserves_question() -> None:
    tokenizer = FakeTokenizer()
    messages, selected, report = fit_runtime_context(
        tokenizer,
        system="Answer from evidence.",
        history=[
            {"role": "user", "content": "old question " * 5},
            {"role": "assistant", "content": "old answer " * 5},
        ],
        question="Does retrieval change weights?",
        results=[
            result("high", "retrieval changes context " * 5, 10.0),
            result("low", "low ranked unrelated text " * 15, 1.0),
        ],
        workspace="temporary evidence summary " * 4,
        context_limit=48,
        reserved_generation_tokens=8,
    )
    assert messages[-1]["content"] == "Does retrieval change weights?"
    assert report.fits
    assert report.total_tokens <= 48
    assert not selected or selected[0].chunk_id == "high"


def test_question_overflow_is_explicit() -> None:
    with pytest.raises(ValueError, match="Current question"):
        fit_runtime_context(
            FakeTokenizer(),
            system="Answer.",
            history=[],
            question="very long question " * 100,
            results=[],
            context_limit=48,
            reserved_generation_tokens=4,
        )


def test_trace_has_plain_fallback_without_ansi() -> None:
    trace = TracePrinter(enabled=True, stream=__import__("io").StringIO())
    rendered = trace.line("context", "10 / 48")
    assert strip_ansi(rendered) == "[context] 10 / 48"


def test_runtime_budget_is_dynamic_and_follow_up_query_keeps_topic() -> None:
    tokenizer = FakeTokenizer()
    history = [
        {"role": "user", "content": "What is a checkpoint?"},
        {"role": "assistant", "content": "A saved learned state."},
    ]
    query = build_retrieval_query("How is that different from runtime state?", history)
    assert "checkpoint" in query
    kept, budget = available_evidence_budget(
        tokenizer,
        system="Answer from guide evidence.",
        history=history,
        question="How is that different from runtime state?",
        context_limit=48,
        reserved_generation_tokens=8,
        ceiling=20,
    )
    assert kept
    assert 1 <= budget <= 20


def test_history_modes_build_distinct_bounded_views() -> None:
    history = [
        {"role": "user", "content": "old discarded topic"},
        {"role": "assistant", "content": "old discarded answer"},
        {"role": "user", "content": "What is a checkpoint?"},
        {"role": "assistant", "content": "assistant answer one"},
        {"role": "user", "content": "What is an artifact?"},
        {"role": "assistant", "content": "assistant answer two"},
    ]

    full = select_history(history, "full", max_user_turns=2)
    user_context = select_history(history, "user-context", max_user_turns=2)
    none = select_history(history, "none", max_user_turns=2)

    assert [message["role"] for message in full.model_history] == [
        "user", "assistant", "user", "assistant"
    ]
    assert "assistant answer" not in user_context.topic_context
    assert "What is a checkpoint?" in user_context.topic_context
    assert user_context.model_history == []
    assert none.retained == []
    assert full.assistant_history_in_model_context is True
    assert user_context.assistant_history_in_model_context is False


def test_retrieval_query_obeys_history_mode() -> None:
    history = [
        {"role": "user", "content": "What is a checkpoint?"},
        {"role": "assistant", "content": "A saved state."},
    ]
    current = "How is it different from an artifact?"

    assert "checkpoint" in build_retrieval_query(current, history, history_mode="user-context")
    assert "checkpoint" in build_retrieval_query(current, history, history_mode="full")
    assert "checkpoint" not in build_retrieval_query(current, history, history_mode="none")


def test_user_context_excludes_assistant_and_preserves_current_question_order() -> None:
    tokenizer = FakeTokenizer()
    view = select_history(
        [
            {"role": "user", "content": "What is a checkpoint?"},
            {"role": "assistant", "content": "assistant text must be absent"},
        ],
        "user-context",
    )
    messages, _, report = fit_runtime_context(
        tokenizer,
        system="Answer from evidence.",
        history=view.model_history,
        topic_context=view.topic_context,
        question="How is it different from an artifact?",
        results=[],
        context_limit=48,
        reserved_generation_tokens=8,
    )

    rendered = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
    assert "What is a checkpoint?" in rendered
    assert "assistant text must be absent" not in rendered
    assert messages[-1]["content"] == "How is it different from an artifact?"
    assert report.topic_context_tokens > 0


def test_compact_model_evidence_preserves_full_source_mapping() -> None:
    chunk = SelectedChunk(
        1,
        "guide-kv",
        "Part IV",
        "Chapter IV.14",
        "7. KV Cache",
        ("Part IV", "Chapter IV.14", "7. KV Cache"),
        12.5,
        5,
        "KV caching reuses prior keys and values.",
        "hash",
        "test",
    )

    compact = model_evidence_text([chunk])
    rich = evidence_text([chunk])
    mapping = evidence_source_map([chunk])

    assert "[Source 1: 7. KV Cache]" in compact
    assert "Part IV > Chapter IV.14 > 7. KV Cache" not in compact
    assert "Part IV > Chapter IV.14 > 7. KV Cache" in rich
    assert mapping[0]["chunk_id"] == "guide-kv"
