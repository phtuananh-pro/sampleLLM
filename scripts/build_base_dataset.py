#!/usr/bin/env python3
"""Build the realized 95/5 FineWeb + guide base corpus with deterministic cycles."""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

try:
    from dataset_utils import BASE_MIXTURE_GENERATOR_VERSION, EOS_TOKEN, atomic_json, read_jsonl, sha256, write_pretraining_document
    from guide_dataset import bundle_fingerprint, load_base
except ModuleNotFoundError:  # imported as scripts.build_base_dataset in tests
    from scripts.dataset_utils import BASE_MIXTURE_GENERATOR_VERSION, EOS_TOKEN, atomic_json, read_jsonl, sha256, write_pretraining_document
    from scripts.guide_dataset import bundle_fingerprint, load_base

ROOT = Path(__file__).resolve().parents[1]


def source_label(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["full", "test"], default="full")
    parser.add_argument("--guide-share", type=float, default=0.05)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    base = ROOT / "data/base"
    public_train = read_jsonl(base / "public/fineweb_train.jsonl")
    public_val = read_jsonl(base / "public/fineweb_validation.jsonl")
    guide_bundle = load_base()
    guide = list(guide_bundle.train)
    public_manifest = json.loads((base / "public/source_manifest.json").read_text(encoding="utf-8"))
    if not public_train or not public_val or not guide:
        raise SystemExit("Prepare FineWeb and guide documents first")
    tokenizer = None
    try:
        from transformers import AutoTokenizer
        tokenizer = AutoTokenizer.from_pretrained(base / "accounting_tokenizer", local_files_only=True)
    except Exception:
        pass
    def tokens(row):
        if row.get("token_count"):
            return int(row["token_count"])
        return len((row.get("text") or "").split())
    public_tokens = sum(tokens(row) for row in public_train)
    guide_tokens_unique = sum(tokens(row) for row in guide)
    target_guide = int(public_tokens * args.guide_share / max(1e-9, 1 - args.guide_share))
    mixed_guide = []
    repeats = 0
    while sum(tokens(row) for row in mixed_guide) < target_guide:
        cycle = list(guide)
        random.Random(args.seed + repeats).shuffle(cycle)
        remaining = target_guide - sum(tokens(row) for row in mixed_guide)
        for row in cycle:
            if remaining <= 0:
                break
            row = dict(row)
            row_tokens = tokens(row)
            # Authored guide rows are immutable.  The final whole document may
            # overshoot the requested ratio slightly; never rewrite its text.
            mixed_guide.append(row)
            remaining -= row_tokens
        repeats += 1
    entries = [(row, "fineweb-edu") for row in public_train] + [(row, "frontier-models-guide") for row in mixed_guide]
    random.Random(args.seed).shuffle(entries)
    train_path, val_path = base / "train.txt", base / "validation.txt"
    with train_path.open("w", encoding="utf-8", newline="\n") as handle:
        train_boundaries = sum(write_pretraining_document(handle, row.get("text", "")) for row, _ in entries)
    with val_path.open("w", encoding="utf-8", newline="\n") as handle:
        validation_boundaries = sum(write_pretraining_document(handle, row.get("text", "")) for row in public_val)
    if train_boundaries != len(entries) or validation_boundaries != len(public_val):
        raise RuntimeError("Base corpus serialization dropped an unexpected empty document")
    realized_guide = sum(tokens(row) for row in mixed_guide)
    manifest = {
        "stage": "base", "generator_version": BASE_MIXTURE_GENERATOR_VERSION, "seed": args.seed,
        "guide_bundle_fingerprint": bundle_fingerprint(),
        "guide_bundle_source_stage": guide_bundle.source_stage,
        "guide_train_source_file": source_label(guide_bundle.train_path),
        "guide_validation_source_file": source_label(guide_bundle.validation_path),
        "profile": args.profile, "guide_share_target": args.guide_share,
        "fineweb_train_documents": len(public_train), "fineweb_train_tokens": public_tokens,
        "fineweb_validation_documents": len(public_val), "fineweb_validation_tokens": sum(tokens(r) for r in public_val),
        "guide_unique_documents": len(guide), "guide_validation_documents": guide_bundle.validation_count,
        "guide_unique_tokens": guide_tokens_unique,
        "guide_realized_tokens": realized_guide, "guide_repeats": repeats,
        "realized_guide_share": realized_guide / max(1, public_tokens + realized_guide),
        "fineweb_dataset": public_manifest.get("dataset"), "fineweb_revision": public_manifest.get("revision"),
        "accounting_tokenizer_fingerprint": sha256(base / "accounting_tokenizer/tokenizer.json"),
        "validation_source": "fineweb-edu-only",
        "document_boundary_token": EOS_TOKEN,
        "train_document_boundaries": train_boundaries,
        "validation_document_boundaries": validation_boundaries,
        "bos_inserted_per_document": False,
        "eos_inserted_per_document": True,
        "eos_policy": "one trailing EOS per logical non-empty source document",
        "accounting_tokenizer": "data/base/accounting_tokenizer (byte-level BPE, approximately 4096; not the final model tokenizer)",
    }
    atomic_json(base / "dataset_manifest.json", manifest)
    print(f"Base corpus: {public_tokens:,} FineWeb tokens + {realized_guide:,} guide tokens ({manifest['realized_guide_share']:.1%} guide)")
    print(f"Guide cycles: {repeats}; validation is FineWeb-only")


if __name__ == "__main__":
    main()
