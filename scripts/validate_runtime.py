#!/usr/bin/env python3
"""Validate a local retrieval index without loading model checkpoints."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.retrieval import DEFAULT_INDEX_DIR, Retriever, ensure_index


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate the guide retrieval index")
    parser.add_argument("--guide", default="guide/fullguide.md")
    parser.add_argument("--index-dir", default=str(DEFAULT_INDEX_DIR))
    parser.add_argument("--query", default="Does retrieval change a model's weights?")
    args = parser.parse_args()
    directory, manifest = ensure_index(args.guide, args.index_dir)
    retriever = Retriever(directory)
    result = retriever.retrieve(args.query, candidate_k=10, top_k=3, max_tokens=420)
    if not result.selected_chunks:
        raise SystemExit("Runtime validation failed: known guide query returned no result")
    print(
        f"OK runtime index: {manifest['chunk_count']} chunks; "
        f"{result.candidate_count} candidates -> {len(result.selected_chunks)} selected; "
        f"sufficiency={result.sufficiency_status}"
    )


if __name__ == "__main__":
    main()
