#!/usr/bin/env python3
"""Stream a bounded FineWeb-Edu subset and account it with a temporary BPE."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

from datasets import load_dataset

from dataset_utils import atomic_json, read_jsonl, sha256, write_jsonl

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
DATASET = "HuggingFaceFW/fineweb-edu"
REVISION = "87f09149ef4734204d70ed1d046ddc9ca3f2b8f9"


def ensure_accounting_tokenizer(force: bool = False):
    output = ROOT / "data/base/accounting_tokenizer"
    marker = output / "accounting_manifest.json"
    expected = {"sample_version": "public-accounting-v1", "vocab_size": 4096, "purpose": "accounting-only"}
    if not force and marker.is_file():
        try:
            if all(json.loads(marker.read_text(encoding="utf-8")).get(k) == v for k, v in expected.items()):
                from transformers import AutoTokenizer
                return AutoTokenizer.from_pretrained(output, local_files_only=True)
        except Exception:
            pass
    output.mkdir(parents=True, exist_ok=True)
    for child in output.iterdir():
        if child.is_file():
            child.unlink()
    sample = ROOT / "data/base/accounting_sample.txt"
    sample.parent.mkdir(parents=True, exist_ok=True)
    sample.write_text("The model predicts the next token.\n" * 10_000, encoding="utf-8")
    from src.train_tokenizer import train_tokenizer
    tokenizer = train_tokenizer(sample, output, vocab_size=4096, model_max_length=256)
    atomic_json(marker, expected)
    return tokenizer


def count(tokenizer, text: str) -> int:
    if hasattr(tokenizer, "backend_tokenizer"):
        return len(tokenizer.backend_tokenizer.encode(text, add_special_tokens=False).ids)
    return len(tokenizer(text, add_special_tokens=False)["input_ids"])


def collect(tokenizer, split: str, target: int, seed: int, buffer_size: int) -> list[dict]:
    stream = load_dataset(DATASET, "sample-10BT", split="train", streaming=True, revision=REVISION)
    # FineWeb-Edu exposes thousands of parquet shards.  On constrained Windows
    # machines, even a modest streaming shuffle buffer can make pyarrow prefetch
    # enough remote ranges to exhaust native memory.  Source-order consumption
    # is deterministic and constant-memory; the realized training corpus is
    # shuffled later by build_base_dataset.py.
    if buffer_size > 1:
        stream = stream.shuffle(seed=seed + (0 if split == "train" else 1), buffer_size=buffer_size)
    rows, total = [], 0
    for row in stream:
        text = (row.get("text") or "").strip()
        if len(text) < 200 or len(text) > 50_000:
            continue
        # FineWeb-Edu's public configuration is a streamed train split.  Use a
        # stable content partition so validation is FineWeb-only but cannot
        # duplicate the first training documents on every run.
        bucket = int(hashlib.sha256(text.encode("utf-8")).hexdigest()[:8], 16) % 100
        if (split == "validation") != (bucket == 0):
            continue
        tokens = count(tokenizer, text)
        if tokens < 32:
            continue
        rows.append({"id": f"fineweb-{split}-{len(rows):07d}", "text": text, "source": "fineweb-edu", "token_count": tokens, "content_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest()})
        total += tokens
        if total >= target:
            break
    if not rows:
        raise RuntimeError("FineWeb stream yielded no usable documents")
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["full", "test"], default="full")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    train_target, val_target = ((95_000_000, 1_000_000) if args.profile == "full" else (8_000, 1_000))
    out = ROOT / "data/base/public"
    manifest_path = out / "source_manifest.json"
    expected = {"dataset": DATASET, "revision": REVISION, "seed": args.seed, "train_target_tokens": train_target, "validation_target_tokens": val_target, "partition": "content-sha256-mod-100-v1"}
    train_path, val_path = out / "fineweb_train.jsonl", out / "fineweb_validation.jsonl"
    if not args.force and train_path.is_file() and val_path.is_file() and manifest_path.is_file() and (ROOT / "data/base/accounting_tokenizer/tokenizer.json").is_file():
        try:
            if all(json.loads(manifest_path.read_text(encoding="utf-8")).get(k) == v for k, v in expected.items()):
                print("Reusing valid FineWeb source data")
                return
        except json.JSONDecodeError:
            pass
    tokenizer = ensure_accounting_tokenizer(args.force)
    # Keep the public collector source-ordered for both profiles.  This avoids
    # native-memory spikes while preserving deterministic seed/provenance in the
    # manifest and deterministic corpus mixing downstream.
    train = collect(tokenizer, "train", train_target, args.seed, 1)
    validation = collect(tokenizer, "validation", val_target, args.seed + 991, 1)
    write_jsonl(train_path, train)
    write_jsonl(val_path, validation)
    train_hashes = {row["content_sha256"] for row in train}
    validation_hashes = {row["content_sha256"] for row in validation}
    if train_hashes & validation_hashes:
        raise RuntimeError("FineWeb train/validation partition unexpectedly overlaps")
    atomic_json(manifest_path, {**expected, "train_documents": len(train), "validation_documents": len(validation), "train_tokens": sum(r["token_count"] for r in train), "validation_tokens": sum(r["token_count"] for r in validation), "train_content_sha256": hashlib.sha256("".join(sorted(train_hashes)).encode()).hexdigest(), "validation_content_sha256": hashlib.sha256("".join(sorted(validation_hashes)).encode()).hexdigest()})
    print(f"FineWeb-Edu source: {len(train)} train documents, {len(validation)} validation documents")


if __name__ == "__main__":
    main()
