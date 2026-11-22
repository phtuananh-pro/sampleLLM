#!/usr/bin/env python3
"""Compose the pinned FineWeb-Edu corpus with geography prose (once generated).

Geography prose must come from the reviewed canonical country source in a
future dataset-generation milestone; this module never fabricates facts.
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
        raise FileNotFoundError(
            f"Missing {path}. Geography corpus generation is the next milestone; "
            "first commit geography/source/countries.jsonl and provenance.json."
        )
    return path


def build(base: Path, geography_share: float, seed: int) -> dict:
    if not 0 < geography_share < 1:
        raise ValueError("geography-share must be between 0 and 1")
    public_train = read_jsonl(require(base / "public/fineweb_train.jsonl"))
    public_val = read_jsonl(require(base / "public/fineweb_validation.jsonl"))
    geo_train = read_jsonl(require(base / "geography_train.jsonl"))
    geo_val = read_jsonl(require(base / "geography_validation.jsonl"))
    if not all((public_train, public_val, geo_train, geo_val)):
        raise ValueError("All four source splits must contain records")
    def tokens(row):
        return int(row.get("token_count") or len(row["text"].split()))
    public_total = sum(tokens(row) for row in public_train)
    target_geo = int(public_total * geography_share / (1 - geography_share))
    selected = []
    remaining = target_geo
    cycle = 0
    while remaining > 0:
        shuffled = geo_train[:]
        random.Random(seed + cycle).shuffle(shuffled)
        for row in shuffled:
            selected.append(row)
            remaining -= tokens(row)
            if remaining <= 0:
                break
        cycle += 1
    train_rows = [(row, "fineweb-edu") for row in public_train] + [(row, "geography") for row in selected]
    random.Random(seed).shuffle(train_rows)
    # Validation must not include copies or paraphrases of training fact records.
    validation_rows = [(row, "fineweb-edu") for row in public_val] + [(row, "geography") for row in geo_val]
    counts = {}
    for filename, entries in (("train.txt", train_rows), ("validation.txt", validation_rows)):
        with (base / filename).open("w", encoding="utf-8", newline="\n") as handle:
            counts[filename] = sum(write_pretraining_document(handle, row["text"]) for row, _ in entries)
        if counts[filename] != len(entries):
            raise ValueError(f"{filename} contains an empty source document")
    realized_geo = sum(tokens(row) for row in selected)
    manifest = {
        "stage": "base", "generator_version": "geography-base-v1",
        "seed": seed, "geography_share_target": geography_share,
        "geography_share_realized": realized_geo / (public_total + realized_geo),
        "public_tokens": public_total, "geography_tokens": realized_geo,
        "fineweb_source_sha256": sha256(require(base / "public/source_manifest.json")),
        "geography_train_sha256": sha256(base / "geography_train.jsonl"),
        "geography_validation_sha256": sha256(base / "geography_validation.jsonl"),
        "canonical_source_sha256": sha256(require(ROOT / "geography/source/countries.jsonl")),
        "document_boundary_token": "<|eos|>", "train_document_boundaries": counts["train.txt"],
        "validation_document_boundaries": counts["validation.txt"],
    }
    atomic_json(base / "dataset_manifest.json", manifest)
    return manifest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=("full", "test"), default="full")
    parser.add_argument("--geography-share", type=float, default=0.10)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    base = ROOT / "data/base"
    base.mkdir(parents=True, exist_ok=True)
    manifest = build(base, args.geography_share, args.seed)
    print(f"Base corpus ready: geography share {manifest['geography_share_realized']:.1%}")


if __name__ == "__main__":
    main()
