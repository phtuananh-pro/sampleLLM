#!/usr/bin/env python3
"""Prepare CPT text from *committed* English Wikipedia paragraphs.

No FineWeb, no new tokenizer, no synthetic fact repetition. Each source passage
is used at most once per split. We use prose separators; native Qwen tokens are
added by the tokenizer during training, not fabricated in the source file.
"""
from __future__ import annotations
import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.dataset_utils import atomic_json, read_jsonl, sha256


# FMg V.4, V.5 (data mixture and continued pretraining): convert the selected Wikipedia JSONL passages into deterministic, shuffled plain-text train/validation corpora; preserve split identity and record source hashes.
def build(folder: Path, seed: int) -> dict:
    train_path = folder / "wikipedia_train.jsonl"
    val_path = folder / "wikipedia_validation.jsonl"
    meta_path = folder / "wikipedia_manifest.json"
    if not all(p.is_file() for p in (train_path, val_path, meta_path)):
        raise FileNotFoundError("Generate Wikipedia datasets first: scripts/build_wikipedia_datasets.py --stage cpt")
    rows = {}
    for name, path in (("train",train_path),("validation",val_path)):
        docs = read_jsonl(path)
        if not docs:
            raise ValueError(f"Empty Wikipedia split: {path}")
        ids = [x["id"] for x in docs]
        if len(ids) != len(set(ids)):
            raise ValueError(f"Duplicate document IDs in {path}")
        rows[name] = docs
    if {d["id"] for d in rows["train"]} & {d["id"] for d in rows["validation"]}:
        raise ValueError("CPT document ID leaked across splits")
    shuffled = rows["train"][:]
    random.Random(seed).shuffle(shuffled)
    counts = {}
    for split, documents in (("train",shuffled),("validation",rows["validation"])):
        dest = folder / f"{split}.txt"
        with dest.open("w",encoding="utf-8",newline="\n") as f:
            for item in documents:
                text = item["text"].strip()
                if not text:
                    raise ValueError(f"Blank Wikipedia document: {item['id']}")
                f.write(text + "\n\n")
        counts[split] = len(documents)
    origin = json.loads(meta_path.read_text(encoding="utf-8"))
    countries = origin.get("countries") or sorted({
        item.get("country_code") for docs in rows.values() for item in docs if item.get("country_code")
    })
    if countries and any(item.get("country_code") not in countries for docs in rows.values() for item in docs):
        raise ValueError("CPT source rows do not match the selected country scope")
    manifest = {
        "stage":"cpt",
        "generator_version":"wikipedia-cpt-v1",
        "seed":seed,
        "countries":countries,
        **({"world_manifest_sha256":origin["world_manifest_sha256"]} if "world_manifest_sha256" in origin else {}),
        "canonical_source_sha256":origin["canonical_source_sha256"],
        "knowledge_manifest_sha256":origin["knowledge_manifest_sha256"],
        "wikipedia_generator_manifest_sha256":sha256(meta_path),
        "wikipedia_train_sha256":sha256(train_path),
        "wikipedia_validation_sha256":sha256(val_path),
        "train_sha256":sha256(folder / "train.txt"),
        "validation_sha256":sha256(folder / "validation.txt"),
        "train_documents":counts["train"],
        "validation_documents":counts["validation"],
        "wikipedia_repetitions":1,
        "fineweb_used":False,
    }
    atomic_json(folder / "dataset_manifest.json",manifest)
    print(f"CPT: {counts['train']} training and {counts['validation']} validation Wikipedia passages; no FineWeb")
    return manifest


# Parse the corpus preparation options and build the local CPT input files.
def main():
    ap=argparse.ArgumentParser(description="Build Wikipedia-only CPT text corpus")
    ap.add_argument("--profile",choices=["test","full"],default="full")
    ap.add_argument("--seed",type=int,default=42)
    ap.add_argument("--force",action="store_true")
    a=ap.parse_args()
    build(ROOT / "data/cpt",a.seed)


if __name__=="__main__":
    main()
