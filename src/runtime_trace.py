"""Structured, learner-readable operational runtime tracing."""

from __future__ import annotations

import json
import os
import re
import sys
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, TextIO


@dataclass(frozen=True)
class RuntimeEvent:
    category: str
    message: str
    metadata: dict[str, Any] = field(default_factory=dict)
    elapsed_ms: float | None = None


class RuntimeTrace:
    """Collect events independently from console rendering."""

    def __init__(
        self,
        enabled: bool = False,
        *,
        detail: bool = False,
        stream: TextIO | None = None,
        json_path: str | Path | None = None,
    ):
        self.enabled = enabled
        self.detail = detail
        self.stream = stream or sys.stdout
        self.color = bool(getattr(self.stream, "isatty", lambda: False)()) and not os.environ.get("NO_COLOR")
        self.events: list[RuntimeEvent] = []
        self.json_path = Path(json_path) if json_path else None

    @staticmethod
    def strip_ansi(text: str) -> str:
        return re.sub(r"\x1b\[[0-9;]*m", "", text)

    def line(self, label: str, message: str) -> str:
        plain = f"[{label}] {message}"
        return f"\x1b[2m{plain}\x1b[0m" if self.enabled and self.color else plain

    def emit(self, category: str, message: str, *, metadata: dict[str, Any] | None = None, elapsed_ms: float | None = None) -> None:
        event = RuntimeEvent(category, message, metadata or {}, elapsed_ms)
        self.events.append(event)
        if self.enabled:
            print(self.line(category, message), file=self.stream)
        if self.json_path:
            self.json_path.parent.mkdir(parents=True, exist_ok=True)
            self.json_path.write_text(
                json.dumps([asdict(item) for item in self.events], ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

    def checkpoint(self, path: str | Path, stage: str, manifest: dict[str, Any], *, mode: str, detail: dict[str, Any] | None = None) -> None:
        self.emit("checkpoint", str(path), metadata={"path": str(path)})
        self.emit("stage", stage, metadata={"stage": stage, "manifest_version": manifest.get("manifest_version", "unknown")})
        self.emit("inference", f"mode={mode}", metadata={"mode": mode, **(detail or {})})

    def render_retrieval(self, result: Any, *, query: str, candidate_k: int, elapsed_ms: float, detail: bool = False) -> None:
        self.emit("retrieve", f'query="{query}"', metadata={"original_query": query})
        self.emit(
            "retrieve",
            f"candidates={result.candidate_count} selected={len(result.selected_chunks)} sufficiency={result.sufficiency_status}",
            metadata={"candidate_count": result.candidate_count, "selected_count": len(result.selected_chunks), "attempts": result.retrieval_attempts, "candidate_k": candidate_k},
            elapsed_ms=elapsed_ms,
        )
        if detail:
            self.emit("retrieve", f'normalized="{result.normalized_query}"')
            self.emit("retrieve", f'expanded="{", ".join(result.expanded_terms) or "none"}"')
            for chunk in result.selected_chunks:
                self.emit(
                    "retrieve",
                    f"{chunk.rank}. {' > '.join(chunk.heading_path)} score={chunk.score:.3f} tokens={chunk.token_count}",
                    metadata={"chunk_id": chunk.chunk_id, "heading_path": list(chunk.heading_path), "reason": chunk.reason},
                )

    def evidence(
        self,
        result: Any,
        *,
        detail: bool = False,
        source_text_tokens: int | None = None,
        serialized_evidence_tokens: int | None = None,
    ) -> None:
        source_tokens = result.selected_token_count if source_text_tokens is None else source_text_tokens
        serialized_tokens = (
            source_tokens if serialized_evidence_tokens is None else serialized_evidence_tokens
        )
        self.emit(
            "evidence",
            (
                f"chunks={len(result.selected_chunks)} source_text_tokens={source_tokens} "
                f"serialized_evidence_tokens={serialized_tokens} "
                f"retriever_budget={result.evidence_budget}"
            ),
            metadata={
                "selected_chunks": len(result.selected_chunks),
                "source_text_tokens": source_tokens,
                "serialized_evidence_tokens": serialized_tokens,
                "retriever_budget": result.evidence_budget,
            },
        )
        if detail:
            for chunk in result.selected_chunks:
                self.emit("evidence", f'chunk={chunk.chunk_id} heading="{chunk.heading}" reason="{chunk.reason}"')

    def context(self, report: dict[str, Any], *, mode: str) -> None:
        self.emit(
            "context",
            f"limit={report.get('context_limit')} prompt={report.get('input_tokens')} generation_reserve={report.get('reserved_generation_tokens')} remaining={max(0, report.get('context_limit', 0) - report.get('total_tokens', report.get('input_tokens', 0)))}",
            metadata={"mode": mode, **report},
        )

    def generation_start(self, mode: str, *, max_new_tokens: int, temperature: float) -> float:
        started = time.perf_counter()
        self.emit("inference", f"generating {'completion' if mode == 'completion' else 'assistant response'}...", metadata={"mode": mode, "max_new_tokens": max_new_tokens, "temperature": temperature})
        return started

    def generation_end(self, started: float, stats: dict[str, Any]) -> None:
        elapsed = time.perf_counter() - started
        self.emit("inference", f"generated={stats.get('generated_tokens', 0)} tokens in {elapsed:.2f}s", metadata={**stats, "elapsed_seconds": elapsed})

    def close(self) -> None:
        if self.json_path and not self.json_path.exists():
            self.json_path.write_text("[]\n", encoding="utf-8")
