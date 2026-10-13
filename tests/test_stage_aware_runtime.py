from io import StringIO

from src.infer import resolve_inference_mode
from src.prompt_builders import build_chat_messages, build_completion_prompt
from src.runtime_trace import RuntimeTrace


def test_stage_modes_are_manifest_driven() -> None:
    assert resolve_inference_mode("auto", "pretraining") == "completion"
    assert resolve_inference_mode("auto", "sft") == "chat"
    assert resolve_inference_mode("auto", "dpo") == "chat"


def test_base_prompt_is_short_non_chat_and_chat_prompt_has_roles() -> None:
    completion = build_completion_prompt("What is a Transformer?", "[Guide]\nA Transformer uses attention.")
    assert "Question:" in completion
    assert completion.endswith("Answer:")
    assert "<|user|>" not in completion
    assert "system" not in completion.lower()

    messages = build_chat_messages(
        "What is a Transformer?",
        "[Guide]\nA Transformer uses attention.",
    )
    assert [message["role"] for message in messages] == ["system", "user"]
    assert "Retrieved guide evidence" in messages[0]["content"]


def test_runtime_trace_collects_structured_events_without_printing_when_disabled() -> None:
    stream = StringIO()
    trace = RuntimeTrace(enabled=False, stream=stream)
    trace.emit("checkpoint", "checkpoints/01_base", metadata={"stage": "pretraining"})
    trace.emit("inference", "mode=completion")
    assert stream.getvalue() == ""
    assert [event.category for event in trace.events] == ["checkpoint", "inference"]
    assert trace.events[0].metadata["stage"] == "pretraining"


def test_runtime_trace_has_readable_plain_fallback() -> None:
    trace = RuntimeTrace(enabled=True, stream=StringIO())
    assert trace.strip_ansi(trace.line("context", "limit=1024")) == "[context] limit=1024"
