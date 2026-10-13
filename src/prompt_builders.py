"""Stage-aware request prompt construction.

Prompt construction is deliberately separate from retrieval and generation:
the same evidence package can be presented as a causal completion to the base
checkpoint or as a chat turn to SFT/DPO checkpoints.
"""

from __future__ import annotations

from typing import Iterable

from .retrieval import SelectedChunk, evidence_text

CHAT_SYSTEM = (
    "Answer the user's question using the supplied Frontier Models Guide evidence. "
    "If the evidence is insufficient, say so rather than inventing a guide claim."
)


def build_completion_prompt(question: str, evidence: str = "") -> str:
    """Build a short non-chat completion prompt for a pretraining checkpoint."""

    if not question.strip():
        raise ValueError("question must not be empty")
    evidence_block = evidence.strip() or "(no guide evidence selected)"
    return (
        "Frontier Models Guide evidence:\n\n"
        f"{evidence_block}\n\n"
        f"Question:\n{question.strip()}\n\n"
        "Answer:"
    )


def build_chat_messages(
    question: str,
    evidence: str = "",
    *,
    history: list[dict[str, str]] | None = None,
    system: str = CHAT_SYSTEM,
) -> list[dict[str, str]]:
    """Build concise system/history/user messages for SFT/DPO."""

    if not question.strip():
        raise ValueError("question must not be empty")
    system_text = system.strip()
    if evidence.strip():
        system_text += "\n\nRetrieved guide evidence:\n" + evidence.strip()
    return [
        {"role": "system", "content": system_text},
        *(history or []),
        {"role": "user", "content": question.strip()},
    ]


def evidence_for_chunks(chunks: Iterable[SelectedChunk]) -> str:
    return evidence_text(chunks)
