#!/usr/bin/env python3
"""Mix single-pass Wikipedia article paragraphs with FineWeb-Edu.

Unlike the old geography template mixer, this never repeats the same Wikipedia
paragraph to chase an artificial ratio. The actual share is reported instead.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

try:
    from .dataset_utils import atomic_json, read_jsonl, sha256, write_pretraining_document
except ImportError:
    from dataset_utils import atomic_json, read_jsonl, sha256, write_pretraining_document

ROOT = Path(__file__).resolve().parents[1]


def require(path: Path) -> Path:
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}; run scripts/prepare_data.py after committing Wikipedia articles")
    return path


def build(base: Path, geography_share: float, seed: int) -> dict:
    """Mix source documents once; share is an advisory target, not a hard constraint."""
    if not 0 < geography_share < 1:
        raise ValueError("geography-share must be between 0 and 1")
    public_train = read_jsonl(require(base / "public/fineweb_train.jsonl"))
    public_val = read_jsonl(require(base / "public/fineweb_validation.jsonl"))
    wiki_train = read_jsonl(require(base / "wikipedia_train.jsonl"))
    wiki_val = read_jsonl(require(base / "wikipedia_validation.jsonl"))
    if not all((public_train, public_val, wiki_train, wiki_val)):
        raise ValueError("All Wikipedia and FineWeb splits must be nonempty")
    def tokens(row):
        return int(row.get("token_count") or len(row["text"].split()))
    public_tokens = sum(tokens(row) for row in public_train)
    wiki_tokens = sum(tokens(row) for row in wiki_train)
    train_rows = [(row, "fineweb-edu") for row in public_train] + [(row, "wikipedia") for row in wiki_train]
    val_rows = [(row, "fineweb-edu") for row in public_val] + [(row, "wikipedia") for row in wiki_val]
    random.Random(seed).shuffle(train_rows)
    counts = {}
    for filename, entries in (("train.txt", train_rows), ("validation.txt", val_rows)):
        with (base / filename).open("w", encoding="utf-8", newline="\n") as handle:
            counts[filename] = sum(write_pretraining_document(handle, row["text"]) for row, _ in entries)
        if counts[filename] != len(entries):
            raise ValueError(f"{filename}: empty source document")
    share = wiki_tokens / (wiki_tokens + public_tokens)
    manifest = {
        "stage": "base", "generator_version": "wikipedia-fineweb-mix-v1",
        "seed": seed, "geography_share_target_advisory": geography_share,
        "geography_share_realized": share,
        "public_tokens": public_tokens, "wikipedia_tokens": wiki_tokens,
        "fineweb_source_sha256": sha256(require(base / "public/source_manifest.json")),
        "wikipedia_train_sha256": sha256(base / "wikipedia_train.jsonl"),
        "wikipedia_validation_sha256": sha256(base / "wikipedia_validation.jsonl"),
        "wikipedia_generator_manifest_sha256": sha256(base / "wikipedia_manifest.json"),
        "canonical_source_sha256": sha256(require(ROOT / "geography/source/countries.jsonl")),
        "document_boundary_token": "<|eos|>",
        "train_document_boundaries": counts["train.txt"],
        "validation_document_boundaries": counts["validation.txt"],
        "wikipedia_train_documents": len(wiki_train),
        "wikipedia_validation_documents": len(wiki_val),
        "wikipedia_repetitions": 1,
    }
    atomic_json(base / "dataset_manifest.json", manifest)
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["test", "full"], default="full")
    parser.add_argument("--geography-share", type=float, default=0.10)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    base = ROOT / "data/base"
    base.mkdir(parents=True, exist_ok=True)
    result = build(base, args.geography_share, args.seed)
    print(f"Base ready: {result['wikipedia_train_documents']} unique Wikipedia passages; "
          f"Wikipedia token share {result['geography_share_realized']:.1%} "
          f"(advisory target {args.geography_share:.0%}; no Wikipedia repetition)")


if __name__ == "__main__":
    main()
