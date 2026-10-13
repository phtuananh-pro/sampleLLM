"""Standalone Retrieval v2 inspection command."""

from __future__ import annotations

import argparse

from .retrieval import DEFAULT_INDEX_DIR, Retriever, ensure_index


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Retrieve and select evidence from the Frontier Models Guide")
    parser.add_argument("--guide", default="guide/fullguide.md")
    parser.add_argument("--query", required=True)
    parser.add_argument("--index-dir", default=str(DEFAULT_INDEX_DIR))
    parser.add_argument("--candidate-k", type=int, default=10)
    parser.add_argument("--top-k", type=int, default=3)
    parser.add_argument("--max-tokens", type=int, default=420)
    parser.add_argument("--max-chars", type=int, default=1800)
    parser.add_argument("--overlap-chars", type=int, default=180)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--show-text", action="store_true")
    parser.add_argument("--show-debug", action="store_true")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    index_dir, manifest = ensure_index(
        args.guide,
        args.index_dir,
        max_chars=args.max_chars,
        overlap_chars=args.overlap_chars,
        force=args.force,
    )
    result = Retriever(index_dir).retrieve(
        args.query,
        candidate_k=args.candidate_k,
        top_k=args.top_k,
        max_tokens=args.max_tokens,
    )
    print(f"Original query: {result.original_query}")
    print(f"Normalized query: {result.normalized_query}")
    print(f"Expanded terms: {', '.join(result.expanded_terms) or '(none)'}")
    print(f"Index: {index_dir} ({manifest['chunk_count']} chunks)")
    print(f"Candidates: {result.candidate_count}; retrieval attempts: {result.retrieval_attempts}")
    print(
        f"Selected evidence: {result.selected_token_count} / {result.evidence_budget} tokens; "
        f"sufficiency={result.sufficiency_status}"
    )
    if result.selection_reasons:
        print("Selection: " + " | ".join(result.selection_reasons))
    if args.show_debug:
        print("\nReranked candidates:")
        for candidate in result.debug_candidates:
            print(
                f"{candidate['rank']}. {candidate['chunk_id']} "
                f"score={candidate['score']:.3f} body={candidate['body_score']:.3f} "
                f"structure={candidate['structural_score']:.3f} "
                f"exact_heading={candidate['exact_heading_match']} "
                f"alias_heading={candidate['alias_heading_match']} "
                f"definition_heading={candidate['definition_heading_match']} "
                f"definition_class={candidate['definition_match_class']}"
            )
    if not result.selected_chunks:
        print("\nNo useful guide evidence was selected.")
        return
    print("\nSelected chunks:")
    for chunk in result.selected_chunks:
        print(
            f"\n{chunk.rank}. {' > '.join(chunk.heading_path) or 'Guide'}\n"
            f"   chunk: {chunk.chunk_id}\n"
            f"   score: {chunk.score:.3f}\n"
            f"   tokens: {chunk.token_count}\n"
            f"   heading_match: exact={chunk.exact_heading_match} alias={chunk.alias_heading_match} "
            f"definition_class={chunk.definition_match_class}\n"
            f"   reason: {chunk.reason}"
        )
        if args.show_text:
            print(f"   {chunk.text.replace(chr(10), ' ')}")


if __name__ == "__main__":
    main()
