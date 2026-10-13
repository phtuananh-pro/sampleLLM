"""Stage-aware one-shot and interactive Retrieval v2 augmented inference."""

from __future__ import annotations

import argparse
import sys
import time
from dataclasses import replace
from pathlib import Path
from typing import Any

from .checkpoint_manifest import validate_checkpoint
from .infer import (
    generate_reply,
    generate_text,
    load_for_inference,
    print_context_debug,
    resolve_inference_mode,
)
from .retrieval import (
    DEFAULT_INDEX_DIR,
    RetrievalResult,
    Retriever,
    ensure_index,
    evidence_source_map,
    evidence_text,
    model_evidence_text,
)
from .runtime_core import (
    DEFAULT_HISTORY_USER_TURNS,
    HISTORY_MODES,
    assess_runtime_sufficiency,
    available_completion_evidence_budget,
    available_evidence_budget,
    bound_history,
    build_retrieval_query,
    fit_completion_context,
    fit_runtime_context,
    select_history,
    token_count,
)
from .runtime_trace import RuntimeTrace

DEFAULT_SYSTEM = (
    "Answer the user's question using the supplied Frontier Models Guide evidence. "
    "If the evidence is insufficient, say so rather than inventing a guide claim."
)
INSUFFICIENT_EVIDENCE_RESPONSE = (
    "The guide does not contain sufficient evidence to answer this question."
)


def _print_text(label: str, value: str) -> None:
    line = f"{label}: {value}"
    try:
        print(line)
    except UnicodeEncodeError:
        encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
        sys.stdout.buffer.write((line + "\n").encode(encoding, errors="replace"))


def _prompt_text(prompt: str | list[dict[str, str]]) -> str:
    if isinstance(prompt, str):
        return prompt
    for message in reversed(prompt):
        if message.get("role") == "user":
            return message["content"]
    raise ValueError("prompt messages must contain a user message")


def _replace_result_selection(retrieval: RetrievalResult, selected: list[Any]) -> RetrievalResult:
    if tuple(selected) == retrieval.selected_chunks:
        return retrieval
    return RetrievalResult(
        **{
            **retrieval.__dict__,
            "selected_chunks": tuple(selected),
            "selected_token_count": sum(chunk.token_count for chunk in selected),
            "remaining_evidence_budget": max(0, retrieval.evidence_budget - sum(chunk.token_count for chunk in selected)),
        }
    )


def answer_with_retrieval(
    model: Any,
    tokenizer: Any,
    retriever: Retriever,
    prompt: str | list[dict[str, str]],
    *,
    mode: str = "chat",
    reasoning_mode: str = "direct",
    retrieval_query: str | None = None,
    history: list[dict[str, str]] | None = None,
    topic_context: str = "",
    candidate_k: int = 10,
    top_k: int = 3,
    evidence_token_budget: int = 420,
    max_new_tokens: int = 128,
    temperature: float = 0.0,
    system: str = DEFAULT_SYSTEM,
    trace: RuntimeTrace | None = None,
) -> tuple[str, dict[str, Any], RetrievalResult]:
    """Run the same retrieval layer with completion or chat conditioning."""

    if mode not in {"completion", "chat"}:
        raise ValueError("mode must be completion or chat")
    if reasoning_mode not in {"direct", "synthesize"}:
        raise ValueError("reasoning_mode must be direct or synthesize")
    if mode == "completion" and reasoning_mode != "direct":
        raise ValueError("synthesize reasoning requires a chat checkpoint")
    question = _prompt_text(prompt)
    query_for_retrieval = retrieval_query or question
    context_limit = int(model.config.max_position_embeddings)
    history = list(history or []) if mode == "chat" else []
    if mode == "completion":
        available = available_completion_evidence_budget(
            tokenizer,
            question=question,
            context_limit=context_limit,
            reserved_generation_tokens=max_new_tokens,
            ceiling=evidence_token_budget,
        )
    else:
        _, available = available_evidence_budget(
            tokenizer,
            system=system,
            history=history,
            topic_context=topic_context,
            question=question,
            context_limit=context_limit,
            reserved_generation_tokens=max_new_tokens,
            ceiling=evidence_token_budget,
        )
    retrieve_started = time.perf_counter()
    retrieval = retriever.retrieve(
        query_for_retrieval,
        candidate_k=candidate_k,
        top_k=top_k,
        max_tokens=available,
    )
    retrieval_ms = (time.perf_counter() - retrieve_started) * 1000
    sufficiency = assess_runtime_sufficiency(question, retrieval)
    retrieval = replace(
        retrieval,
        sufficiency_status=sufficiency.status,
        selection_reasons=(
            *retrieval.selection_reasons,
            f"runtime sufficiency gate: {sufficiency.status} ({sufficiency.reason})",
        ),
    )
    if trace:
        trace.render_retrieval(retrieval, query=query_for_retrieval, candidate_k=candidate_k, elapsed_ms=retrieval_ms, detail=trace.detail)
        trace.emit(
            "runtime",
            (
                f"sufficiency={sufficiency.status} coverage={sufficiency.coverage:.2f} "
                f"supporting_chunks={sufficiency.supporting_chunks}"
            ),
            metadata=sufficiency.as_dict(),
        )
    if sufficiency.status == "insufficient":
        if trace:
            serialized_evidence = model_evidence_text(retrieval.selected_chunks)
            trace.evidence(
                retrieval,
                detail=trace.detail,
                source_text_tokens=sum(token_count(tokenizer, chunk.text) for chunk in retrieval.selected_chunks),
                serialized_evidence_tokens=token_count(tokenizer, serialized_evidence) if serialized_evidence else 0,
            )
            trace.emit("runtime", "generation skipped: insufficient guide evidence")
        skipped_context = {
            "context_limit": context_limit,
            "instruction_tokens": 0,
            "question_tokens": 0,
            "conversation_tokens": 0,
            "topic_context_tokens": 0,
            "source_text_tokens": 0,
            "serialized_evidence_tokens": 0,
            "evidence_tokens": 0,
            "workspace_tokens": 0,
            "input_tokens": 0,
            "reserved_generation_tokens": max_new_tokens,
            "total_tokens": max_new_tokens,
            "remaining_capacity": max(0, context_limit - max_new_tokens),
            "fits": True,
        }
        stats = {
            "input_tokens": 0,
            "generated_tokens": 0,
            "generation_seconds": 0.0,
            "tokens_per_second": 0.0,
            "max_new_tokens": max_new_tokens,
            "mode": mode,
            "reasoning_mode": reasoning_mode,
            "synthesis": {},
            "workspace": "",
            "context": skipped_context,
            "retrieval": retrieval.as_dict(),
            "sufficiency": sufficiency.as_dict(),
            "evidence_sources": evidence_source_map(retrieval.selected_chunks),
            "generation_skipped": True,
            "skip_reason": "insufficient guide evidence",
        }
        return INSUFFICIENT_EVIDENCE_RESPONSE, stats, retrieval
    if mode == "completion":
        formatted, selected, budget = fit_completion_context(
            tokenizer,
            question=question,
            results=retrieval,
            context_limit=context_limit,
            reserved_generation_tokens=max_new_tokens,
        )
        retrieval = _replace_result_selection(retrieval, selected)
        if trace:
            trace.evidence(
                retrieval,
                detail=trace.detail,
                source_text_tokens=budget.source_text_tokens,
                serialized_evidence_tokens=budget.serialized_evidence_tokens,
            )
            trace.context(budget.as_dict(), mode=mode)
            generation_started = trace.generation_start(mode, max_new_tokens=max_new_tokens, temperature=temperature)
        answer, stats = generate_text(
            model,
            tokenizer,
            formatted,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
        )
    else:
        workspace = ""
        synthesis_stats: dict[str, Any] = {}
        if reasoning_mode == "synthesize":
            synthesis_system = (
                "Create a short evidence workspace using only the supplied guide passages. "
                "Do not add unsupported claims."
            )
            synthesis_messages, _, synthesis_budget = fit_runtime_context(
                tokenizer,
                system=synthesis_system,
                history=history,
                topic_context=topic_context,
                question=question,
                results=retrieval,
                context_limit=context_limit,
                reserved_generation_tokens=min(96, max_new_tokens),
            )
            if trace:
                trace.emit("inference", "pass 1/2: evidence workspace synthesis")
                synthesis_started = trace.generation_start("chat", max_new_tokens=min(96, max_new_tokens), temperature=0.0)
            workspace, synthesis_stats_raw = generate_reply(
                model,
                tokenizer,
                synthesis_messages,
                mode="chat",
                max_new_tokens=min(96, max_new_tokens),
                temperature=0.0,
            )
            synthesis_stats = {**synthesis_stats_raw, "context": synthesis_budget.as_dict()}
            if trace:
                trace.generation_end(synthesis_started, synthesis_stats_raw)
        messages, selected, budget = fit_runtime_context(
            tokenizer,
            system=system,
            history=history,
            topic_context=topic_context,
            question=question,
            results=retrieval,
            workspace=workspace,
            context_limit=context_limit,
            reserved_generation_tokens=max_new_tokens,
        )
        retrieval = _replace_result_selection(retrieval, selected)
        if trace:
            trace.evidence(
                retrieval,
                detail=trace.detail,
                source_text_tokens=budget.source_text_tokens,
                serialized_evidence_tokens=budget.serialized_evidence_tokens,
            )
            trace.context(budget.as_dict(), mode=mode)
            generation_started = trace.generation_start(mode, max_new_tokens=max_new_tokens, temperature=temperature)
        answer, stats = generate_reply(
            model,
            tokenizer,
            messages,
            mode=mode,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
        )
    if trace:
        trace.generation_end(generation_started, stats)
    stats = {
        **stats,
        "mode": mode,
        "reasoning_mode": reasoning_mode,
        "synthesis": synthesis_stats if mode == "chat" else {},
        "workspace": workspace if mode == "chat" else "",
        "context": budget.as_dict(),
        "retrieval": retrieval.as_dict(),
        "sufficiency": sufficiency.as_dict(),
        "evidence_sources": evidence_source_map(retrieval.selected_chunks),
        "generation_skipped": False,
    }
    return answer, stats, retrieval


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Answer one question with stage-aware Retrieval v2")
    parser.add_argument("--checkpoint", default="checkpoints/03_dpo")
    parser.add_argument("--guide", default="guide/fullguide.md")
    parser.add_argument("--index-dir", default=str(DEFAULT_INDEX_DIR))
    parser.add_argument("--prompt", help="Answer one question; omit it to open the interactive session")
    parser.add_argument(
        "--mode",
        choices=["auto", "completion", "chat", "interactive"],
        default="auto",
        help="auto selects completion/chat from checkpoint stage; interactive opens a reusable session",
    )
    parser.add_argument("--system", default=DEFAULT_SYSTEM)
    parser.add_argument("--reasoning-mode", choices=["direct", "synthesize"], default="direct")
    parser.add_argument("--candidate-k", type=int, default=10)
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--evidence-token-budget", "--max-tokens", type=int, default=420)
    parser.add_argument("--max-new-tokens", type=int, default=128)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--force", action="store_true", help="Rebuild the local retrieval index")
    parser.add_argument("--show-sources", action="store_true")
    parser.add_argument("--show-evidence", action="store_true")
    parser.add_argument("--show-runtime", action="store_true")
    parser.add_argument("--show-runtime-detail", action="store_true")
    parser.add_argument("--trace-json")
    parser.add_argument("--show-debug", action="store_true")
    parser.add_argument("--show-context-text", action="store_true")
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
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    return parser


def _print_turn(
    question: str,
    answer: str,
    stats: dict[str, Any],
    retrieval: RetrievalResult,
    *,
    mode: str,
    stage: str,
    show_sources: bool,
    show_evidence: bool,
    show_debug: bool,
    show_context_text: bool,
) -> None:
    """Render one retrieval-assisted turn without loading any runtime state."""

    print(f"Query: {question}")
    print(f"Stage: {stage}; mode: {mode}")
    print(f"Normalized query: {retrieval.normalized_query}")
    print(f"Candidates: {retrieval.candidate_count}; sufficiency: {retrieval.sufficiency_status}")
    print(f"Context: {stats['context']}")
    _print_text("Completion" if mode == "completion" else "Assistant", answer or "(special-token-only output)")
    print(
        f"[{stats['input_tokens']} input tokens, {stats['generated_tokens']} generated, "
        f"{stats['generation_seconds']:.3f}s, {stats['tokens_per_second']:.1f} token/s]"
    )
    if show_sources:
        print("Sources:")
        for chunk in retrieval.selected_chunks:
            print(f"- {' > '.join(chunk.heading_path)} [{chunk.chunk_id}] score={chunk.score:.3f}")
    if show_evidence:
        print("Evidence:")
        print(evidence_text(retrieval.selected_chunks))
    if show_debug:
        print("Retrieval debug:")
        for candidate in retrieval.debug_candidates:
            print(f"- {candidate}")
    if show_context_text:
        print_context_debug(stats)


def main() -> None:
    args = build_parser().parse_args()
    manifest = validate_checkpoint(args.checkpoint, check_context=False)
    mode = resolve_inference_mode(
        "auto" if args.mode == "interactive" else args.mode,
        manifest["stage"],
    )
    if args.reasoning_mode == "synthesize" and mode == "completion":
        raise ValueError("--reasoning-mode synthesize is only available for SFT/DPO chat checkpoints")
    history_mode = "full" if args.conversation else args.history_mode
    if args.history_user_turns < 1:
        raise ValueError("--history-user-turns must be positive")
    if mode == "completion":
        history_mode = "none"
    trace = RuntimeTrace(
        args.show_runtime or args.show_runtime_detail,
        detail=args.show_runtime_detail or args.show_debug,
        json_path=args.trace_json,
    )
    trace.checkpoint(args.checkpoint, manifest["stage"], manifest, mode=mode, detail={"context": manifest.get("context_length")})
    index_dir, _ = ensure_index(args.guide, args.index_dir, force=args.force)
    retriever = Retriever(index_dir)
    model, tokenizer, _ = load_for_inference(args.checkpoint, args.device, runtime_validation=True)
    history: list[dict[str, str]] = []

    def answer(question: str) -> None:
        nonlocal history
        history_view = select_history(
            history,
            history_mode,
            max_user_turns=args.history_user_turns,
        )
        turn_history = history_view.model_history if mode == "chat" else []
        retrieval_query = (
            build_retrieval_query(
                question,
                history,
                history_mode=history_mode,
                max_user_turns=args.history_user_turns,
            )
            if mode == "chat"
            else None
        )
        result, stats, retrieval = answer_with_retrieval(
            model,
            tokenizer,
            retriever,
            question,
            mode=mode,
            reasoning_mode=args.reasoning_mode,
            retrieval_query=retrieval_query,
            history=turn_history,
            topic_context=history_view.topic_context if mode == "chat" else "",
            candidate_k=args.candidate_k,
            top_k=args.top_k,
            evidence_token_budget=args.evidence_token_budget,
            max_new_tokens=args.max_new_tokens,
            temperature=args.temperature,
            system=args.system,
            trace=trace,
        )
        _print_turn(
            question,
            result,
            stats,
            retrieval,
            mode=mode,
            stage=manifest["stage"],
            show_sources=args.show_sources,
            show_evidence=args.show_evidence,
            show_debug=args.show_debug,
            show_context_text=args.show_context_text,
        )
        if mode == "chat" and history_mode != "none":
            history.extend(
                [
                    {"role": "user", "content": question},
                    {"role": "assistant", "content": result or "(special-token-only output)"},
                ]
            )
            history = bound_history(history, max_user_turns=args.history_user_turns)

    try:
        if args.prompt is not None:
            answer(args.prompt)
            return
        prompt_label = "Prompt" if mode == "completion" else "User"
        print(
            f"Mode: {mode}; history_mode={history_mode}. Type 'exit' or 'quit' to stop. "
            "The model weights remain fixed."
        )
        while True:
            try:
                question = input(f"{prompt_label} > ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if question.casefold() in {"exit", "quit"}:
                break
            if question:
                answer(question)
    finally:
        trace.close()


if __name__ == "__main__":
    main()
