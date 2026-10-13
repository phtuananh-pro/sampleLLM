"""Compare any checkpoint under direct, Retrieval v2, and runtime modes."""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path
from typing import Any

from .checkpoint_manifest import validate_checkpoint
from .data import load_jsonl
from .infer import generate_reply, generate_text, resolve_inference_mode
from .infer_with_retrieval import answer_with_retrieval
from .retrieval import DEFAULT_INDEX_DIR
from .runtime_chat import GuideRuntime


def _question(prompt: list[dict[str, str]]) -> str:
    for message in reversed(prompt):
        if message.get("role") == "user":
            return message["content"]
    raise ValueError("evaluation prompt must contain a user message")


def _source_dict(chunk: Any) -> dict[str, Any]:
    return {
        "chunk_id": chunk.chunk_id,
        "heading_path": list(chunk.heading_path),
        "score": chunk.score,
        "token_count": chunk.token_count,
    }


def run_comparison(
    checkpoint: str | Path,
    guide: str | Path,
    eval_data: str | Path,
    *,
    index_dir: str | Path = DEFAULT_INDEX_DIR,
    max_prompts: int | None = None,
    candidate_k: int = 10,
    top_k: int = 3,
    evidence_token_budget: int = 420,
    max_new_tokens: int = 128,
    device: str = "auto",
    include_synthesis: bool = False,
) -> list[dict[str, Any]]:
    manifest = validate_checkpoint(checkpoint)
    stage_mode = resolve_inference_mode("auto", manifest["stage"])
    records = load_jsonl(eval_data)
    if max_prompts is not None:
        records = records[:max_prompts]
    if any(record.get("training_use") is not False for record in records):
        raise ValueError("Runtime comparison requires held-out records with training_use=false")

    runtime = GuideRuntime(
        checkpoint,
        guide,
        index_dir=index_dir,
        candidate_k=candidate_k,
        top_k=top_k,
        evidence_token_budget=evidence_token_budget,
        max_new_tokens=max_new_tokens,
        device=device,
        reasoning_mode="direct",
    )
    synthesis_runtime = None
    if include_synthesis and stage_mode == "chat":
        synthesis_runtime = GuideRuntime(
            checkpoint,
            guide,
            index_dir=index_dir,
            candidate_k=candidate_k,
            top_k=top_k,
            evidence_token_budget=evidence_token_budget,
            max_new_tokens=max_new_tokens,
            device=device,
            reasoning_mode="synthesize",
        )
    results: list[dict[str, Any]] = []
    for record in records:
        prompt = record["prompt"]
        question = _question(prompt)
        direct_started = time.perf_counter()
        if stage_mode == "completion":
            direct_text, direct_stats = generate_text(
                runtime.model,
                runtime.tokenizer,
                question,
                max_new_tokens=max_new_tokens,
            )
        else:
            direct_text, direct_stats = generate_reply(
                runtime.model,
                runtime.tokenizer,
                prompt,
                mode=stage_mode,
                max_new_tokens=max_new_tokens,
            )
        direct_stats = {**direct_stats, "latency_seconds": time.perf_counter() - direct_started}
        rag_text, rag_stats, rag_result = answer_with_retrieval(
            runtime.model,
            runtime.tokenizer,
            runtime.retriever,
            prompt,
            mode=stage_mode,
            candidate_k=candidate_k,
            top_k=top_k,
            evidence_token_budget=evidence_token_budget,
            max_new_tokens=max_new_tokens,
        )
        runtime.clear()
        full = runtime.answer(question)
        modes: dict[str, Any] = {
            "direct": {"response": direct_text, "stats": direct_stats, "sources": []},
            "retrieval": {
                "response": rag_text,
                "stats": rag_stats,
                "sources": [_source_dict(chunk) for chunk in rag_result.selected_chunks],
                "sufficiency": rag_result.sufficiency_status,
            },
            "runtime": {
                "response": full["text"],
                "stats": full["stats"],
                "context": full["context"],
                "sources": [_source_dict(chunk) for chunk in full["sources"]],
                "sufficiency": full["retrieval"].sufficiency_status,
            },
        }
        if synthesis_runtime is not None:
            synthesis_runtime.clear()
            synthesized = synthesis_runtime.answer(question)
            modes["runtime_synthesize"] = {
                "response": synthesized["text"],
                "stats": synthesized["stats"],
                "context": synthesized["context"],
                "sources": [_source_dict(chunk) for chunk in synthesized["sources"]],
                "sufficiency": synthesized["retrieval"].sufficiency_status,
            }
        result = {
            "id": record.get("id"),
            "question": question,
            "reference_answer": record.get("reference_answer", ""),
            "modes": modes,
        }
        results.append(result)
        print("\n" + "=" * 80)
        print(f"Question: {question}")
        for mode, value in modes.items():
            print(f"\n[{mode}; sufficiency={value.get('sufficiency', 'n/a')}]\n{value['response'] or '(empty)'}")
            if value["sources"]:
                print("Sources: " + "; ".join(" > ".join(source["heading_path"]) for source in value["sources"]))
        print(f"\nReference: {result['reference_answer']}")
    print("\nSame checkpoint, different request-time systems: this is an educational comparison, not a winner score.")
    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Compare direct and Retrieval v2 guide answering for any checkpoint stage")
    parser.add_argument("--checkpoint", default="checkpoints/03_dpo")
    parser.add_argument("--guide", default="guide/fullguide.md")
    parser.add_argument("--eval-data", default="guide/dataset/data/eval/guide_eval.jsonl")
    parser.add_argument("--index-dir", default=str(DEFAULT_INDEX_DIR))
    parser.add_argument("--max-prompts", type=int)
    parser.add_argument("--candidate-k", type=int, default=10)
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--evidence-token-budget", type=int, default=420)
    parser.add_argument("--max-new-tokens", type=int, default=128)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--include-synthesis", action="store_true")
    parser.add_argument("--json-output")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    results = run_comparison(
        args.checkpoint,
        args.guide,
        args.eval_data,
        index_dir=args.index_dir,
        max_prompts=args.max_prompts,
        candidate_k=args.candidate_k,
        top_k=args.top_k,
        evidence_token_budget=args.evidence_token_budget,
        max_new_tokens=args.max_new_tokens,
        device=args.device,
        include_synthesis=args.include_synthesis,
    )
    if args.json_output:
        Path(args.json_output).write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
