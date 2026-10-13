"""Stage-aware interactive Retrieval v2 runtime."""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Any

from .checkpoint_manifest import validate_checkpoint
from .infer import load_for_inference, print_context_debug, resolve_inference_mode
from .infer_with_retrieval import answer_with_retrieval
from .retrieval import DEFAULT_INDEX_DIR, RetrievalResult, Retriever, ensure_index, evidence_text
from .runtime_trace import RuntimeTrace
from .runtime_core import (
    DEFAULT_HISTORY_USER_TURNS,
    HISTORY_MODES,
    bound_history,
    build_retrieval_query,
    select_history,
    validate_history_mode,
)

DEFAULT_SYSTEM = (
    "Answer the user's question using the supplied Frontier Models Guide evidence. "
    "If the evidence is insufficient, say so rather than inventing a guide claim."
)

# Kept as compatibility names for existing tests/imports.
TracePrinter = RuntimeTrace


def strip_ansi(text: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*m", "", text)


class GuideRuntime:
    """Frozen base/SFT/DPO checkpoint plus shared Retrieval v2 machinery."""

    def __init__(
        self,
        checkpoint: str | Path,
        guide: str | Path,
        *,
        index_dir: str | Path = DEFAULT_INDEX_DIR,
        candidate_k: int = 10,
        top_k: int = 3,
        evidence_token_budget: int = 420,
        max_new_tokens: int = 128,
        temperature: float = 0.0,
        reasoning_mode: str = "direct",
        device: str = "auto",
        show_runtime: bool = False,
        show_runtime_detail: bool = False,
        show_sources: bool = False,
        show_evidence: bool = False,
        show_context_text: bool = False,
        history_mode: str = "user-context",
        history_user_turns: int = DEFAULT_HISTORY_USER_TURNS,
        conversation: bool | None = None,
        trace_json: str | Path | None = None,
        force_index: bool = False,
        system: str = DEFAULT_SYSTEM,
    ):
        if reasoning_mode not in {"direct", "synthesize"}:
            raise ValueError("reasoning_mode must be direct or synthesize")
        manifest = validate_checkpoint(checkpoint, check_context=False)
        self.checkpoint = Path(checkpoint)
        self.guide = Path(guide)
        self.stage = manifest["stage"]
        self.mode = resolve_inference_mode("auto", self.stage)
        self.model, self.tokenizer, self.manifest = load_for_inference(checkpoint, device, runtime_validation=True)
        index_path, self.index_manifest = ensure_index(self.guide, index_dir, force=force_index)
        self.retriever = Retriever(index_path)
        self.candidate_k = candidate_k
        self.top_k = top_k
        self.evidence_token_budget = evidence_token_budget
        self.max_new_tokens = max_new_tokens
        self.temperature = temperature
        self.reasoning_mode = reasoning_mode
        if self.mode == "completion" and reasoning_mode == "synthesize":
            raise ValueError("reasoning-mode synthesize is only available for SFT/DPO chat checkpoints")
        self.system = system
        self.show_sources = show_sources
        self.show_evidence = show_evidence
        if conversation is not None:
            history_mode = "full" if conversation else "none"
        self.history_mode = validate_history_mode(history_mode) if self.mode == "chat" else "none"
        if history_user_turns < 1:
            raise ValueError("history_user_turns must be positive")
        self.history_user_turns = history_user_turns
        self.show_context_text = show_context_text
        self.trace = RuntimeTrace(
            show_runtime or show_runtime_detail,
            detail=show_runtime_detail,
            json_path=trace_json,
        )
        self.trace.checkpoint(
            self.checkpoint,
            self.stage,
            self.manifest,
            mode=self.mode,
            detail={
                "model_context": int(self.model.config.max_position_embeddings),
                "tokenizer_max_length": int(getattr(self.tokenizer, "model_max_length", 0) or 0),
            },
        )
        for warning in self.manifest.get("runtime_warnings", []):
            self.trace.emit("warning", warning)
        self.history: list[dict[str, str]] = []
        self.last_retrieval: RetrievalResult | None = None
        self.last_response: dict[str, Any] | None = None

    def answer(self, question: str) -> dict[str, Any]:
        if not question.strip():
            raise ValueError("question must not be empty")
        history_view = select_history(
            self.history,
            self.history_mode,
            max_user_turns=self.history_user_turns,
        )
        history = history_view.model_history if self.mode == "chat" else []
        retrieval_query = build_retrieval_query(
            question,
            self.history,
            history_mode=self.history_mode,
            max_user_turns=self.history_user_turns,
        )
        answer, stats, retrieval = answer_with_retrieval(
            self.model,
            self.tokenizer,
            self.retriever,
            question,
            mode=self.mode,
            reasoning_mode=self.reasoning_mode,
            retrieval_query=retrieval_query,
            history=history,
            topic_context=history_view.topic_context if self.mode == "chat" else "",
            candidate_k=self.candidate_k,
            top_k=self.top_k,
            evidence_token_budget=self.evidence_token_budget,
            max_new_tokens=self.max_new_tokens,
            temperature=self.temperature,
            system=self.system,
            trace=self.trace,
        )
        self.last_retrieval = retrieval
        if (
            self.mode == "chat"
            and self.history_mode != "none"
            and not stats.get("generation_skipped", False)
        ):
            self.history.extend(
                [
                    {"role": "user", "content": question},
                    {"role": "assistant", "content": answer or "(special-token-only output)"},
                ]
            )
            self.history[:] = bound_history(
                self.history,
                max_user_turns=self.history_user_turns,
            )
        response = {
            "text": answer,
            "retrieval": retrieval,
            "sources": retrieval.selected_chunks,
            "workspace": stats.get("workspace", ""),
            "context": stats["context"],
            "stats": {
                **stats,
                "stage": self.stage,
                "mode": self.mode,
                "history_mode": self.history_mode,
                "runtime_reasoning_mode": self.reasoning_mode,
            },
        }
        if self.show_sources:
            print("Sources:")
            for chunk in retrieval.selected_chunks:
                print(f"- {' > '.join(chunk.heading_path)} [{chunk.chunk_id}] score={chunk.score:.3f}")
        if self.show_evidence:
            print("Evidence:")
            print(evidence_text(retrieval.selected_chunks))
        if self.show_context_text:
            print_context_debug(stats)
        self.last_response = response
        return response

    def clear(self) -> None:
        self.history.clear()
        self.last_retrieval = None
        self.last_response = None

    def interactive(self) -> None:
        print(
            f"Guide runtime ready (stage={self.stage}, mode={self.mode}, "
            f"history_mode={self.history_mode}). Commands: /help, /clear, /sources, /status, /exit"
        )
        while True:
            try:
                raw = input("You> ")
            except (EOFError, KeyboardInterrupt):
                print()
                self.trace.close()
                return
            question = raw.strip()
            if not question:
                continue
            command = question.casefold()
            if command in {"/exit", "/quit"}:
                self.trace.close()
                return
            if command == "/help":
                print("Ask about guide/fullguide.md. /clear /sources /status /exit")
                continue
            if command == "/clear":
                self.clear()
                print("Conversation history cleared.")
                continue
            if command == "/sources":
                if not self.last_retrieval or not self.last_retrieval.selected_chunks:
                    print("No selected sources for the current turn.")
                else:
                    for chunk in self.last_retrieval.selected_chunks:
                        print(f"- {' > '.join(chunk.heading_path)} [{chunk.chunk_id}] score={chunk.score:.3f}")
                continue
            if command == "/status":
                history_view = select_history(
                    self.history,
                    self.history_mode,
                    max_user_turns=self.history_user_turns,
                )
                print(
                    f"checkpoint={self.checkpoint} stage={self.stage} mode={self.mode} "
                    f"history_mode={self.history_mode} "
                    f"retained_user_turns={history_view.retained_user_turns} "
                    f"retained_assistant_turns={history_view.retained_assistant_turns} "
                    "assistant_history_in_model_context="
                    f"{str(history_view.assistant_history_in_model_context).lower()} "
                    f"context_limit={self.model.config.max_position_embeddings}"
                )
                continue
            try:
                response = self.answer(question)
            except Exception as error:
                print(f"Error: {error}")
                continue
            label = "Completion" if self.mode == "completion" else "Assistant"
            print(f"{label}> {response['text'] or '(special-token-only output)'}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Interactive stage-aware Retrieval v2 runtime")
    parser.add_argument("--checkpoint", default="checkpoints/03_dpo")
    parser.add_argument("--guide", default="guide/fullguide.md")
    parser.add_argument("--index-dir", default=str(DEFAULT_INDEX_DIR))
    parser.add_argument("--candidate-k", type=int, default=10)
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--evidence-token-budget", type=int, default=420)
    parser.add_argument("--max-new-tokens", type=int, default=128)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--reasoning-mode", choices=["direct", "synthesize"], default="direct")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument(
        "--history-mode",
        choices=sorted(HISTORY_MODES),
        default="user-context",
    )
    parser.add_argument(
        "--history-user-turns",
        type=int,
        default=DEFAULT_HISTORY_USER_TURNS,
    )
    parser.add_argument(
        "--conversation",
        action="store_true",
        help="deprecated compatibility alias for --history-mode full",
    )
    parser.add_argument("--show-runtime", action="store_true")
    parser.add_argument("--show-runtime-detail", action="store_true")
    parser.add_argument("--show-sources", action="store_true")
    parser.add_argument("--show-evidence", action="store_true")
    parser.add_argument("--show-context-text", action="store_true")
    parser.add_argument("--trace-json")
    parser.add_argument("--force", action="store_true", help="Rebuild the retrieval index")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    runtime = GuideRuntime(
        args.checkpoint,
        args.guide,
        index_dir=args.index_dir,
        candidate_k=args.candidate_k,
        top_k=args.top_k,
        evidence_token_budget=args.evidence_token_budget,
        max_new_tokens=args.max_new_tokens,
        temperature=args.temperature,
        reasoning_mode=args.reasoning_mode,
        device=args.device,
        history_mode="full" if args.conversation else args.history_mode,
        history_user_turns=args.history_user_turns,
        show_runtime=args.show_runtime,
        show_runtime_detail=args.show_runtime_detail,
        show_sources=args.show_sources,
        show_evidence=args.show_evidence,
        show_context_text=args.show_context_text,
        trace_json=args.trace_json,
        force_index=args.force,
    )
    runtime.interactive()


if __name__ == "__main__":
    main()
