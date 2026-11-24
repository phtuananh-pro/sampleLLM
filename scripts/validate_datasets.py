#!/usr/bin/env python3
"""Stage-data checks for the future geography corpus; no dataset generation."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from geography_generation.validate_geography_source import (
    DEFAULT_SOURCE, DEFAULT_PROVENANCE, validate_source, validate_provenance,
)
from src.constants import EOS_TOKEN
from src.data import validate_dpo_record, validate_sft_record
from scripts.wikipedia_knowledge import load_snapshot, KNOWLEDGE, sha256 as wiki_sha256

def need(path):
    if not path.is_file():
        raise FileNotFoundError(
            f"Missing {path}. Commit and validate geography/source first, then generate stage datasets."
        )
    return path


def load(path):
    rows = []
    for index, line in enumerate(need(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            raise ValueError(f"{path}:{index}: unexpected empty line")
        rows.append(json.loads(line))
    if not rows:
        raise ValueError(f"Empty dataset: {path}")
    return rows


def digest(path):
    return hashlib.sha256(need(path).read_bytes()).hexdigest()


def manifest(stage):
    return json.loads(need(ROOT / f"data/{stage}/dataset_manifest.json").read_text(encoding="utf-8"))


def check_source():
    n, hashval = validate_source(DEFAULT_SOURCE)
    validate_provenance(DEFAULT_PROVENANCE, hashval)
    return n, hashval


def validate_base(base=None):
    base = Path(base) if base is not None else ROOT / "data/base"
    m = json.loads(need(base / "dataset_manifest.json").read_text(encoding="utf-8"))
    train = need(base / "train.txt").read_text(encoding="utf-8")
    val = need(base / "validation.txt").read_text(encoding="utf-8")
    for label, content in (("train",train),("validation",val)):
        if not content.strip() or EOS_TOKEN not in content:
            raise ValueError(f"base {label}: missing EOS-delimited documents")
        expected = m.get(f"{label}_document_boundaries")
        if expected is not None and content.count(EOS_TOKEN) != expected:
            raise ValueError(f"base {label}: EOS count mismatch")
    if base == ROOT / "data/base":
        _, source_hash = check_source()
        load_snapshot()
        require(m.get("wikipedia_generator_manifest_sha256") == digest(base / "wikipedia_manifest.json"), "Base knowledge manifest fingerprint mismatch")
        require(m.get("wikipedia_repetitions") == 1, "Base Wikipedia passages must not be repeated")
        if m.get("canonical_source_sha256") != source_hash:
            raise ValueError("Base manifest canonical source fingerprint mismatch")
        if m.get("wikipedia_train_sha256") != digest(base / "wikipedia_train.jsonl"):
            raise ValueError("Base Wikipedia train fingerprint mismatch")
        if m.get("wikipedia_validation_sha256") != digest(base / "wikipedia_validation.jsonl"):
            raise ValueError("Base Wikipedia validation fingerprint mismatch")
    print("OK base: EOS boundaries and geography provenance")


def normalized_prompt(row):
    return json.dumps(row.get("prompt"),ensure_ascii=False,sort_keys=True,separators=(",",":"))


def validate_stage(stage):
    _, source_hash = check_source()
    load_snapshot()
    base = ROOT / "data" / stage
    m = manifest(stage)
    rows_train = load(base / "train.jsonl")
    rows_val = load(base / "validation.jsonl")
    all_rows = rows_train + rows_val
    checker = validate_sft_record if stage == "sft" else validate_dpo_record
    for index, record in enumerate(all_rows, 1):
        checker(record, f"{stage}:{index}")
    ids = [row.get("id") for row in all_rows]
    if any(not isinstance(key,str) or not key for key in ids) or len(set(ids)) != len(ids):
        raise ValueError(f"{stage}: missing/duplicate IDs across train and validation")
    if set(map(normalized_prompt,rows_train)) & set(map(normalized_prompt,rows_val)):
        raise ValueError(f"{stage}: prompt leakage between train and validation")
    if m.get("train") != len(rows_train) or m.get("validation") != len(rows_val):
        raise ValueError(f"{stage}: manifest row counts mismatch")
    if m.get("canonical_source_sha256") != source_hash:
        raise ValueError(f"{stage}: canonical source fingerprint missing or stale")
    if m.get("knowledge_manifest_sha256") != wiki_sha256(KNOWLEDGE / "manifest.json"):
        raise ValueError(f"{stage}: Wikipedia snapshot fingerprint missing or stale")
    if stage == "dpo":
        # A style comparison must hold facts constant across chosen and rejected.
        for row in all_rows:
            if not row.get("fact_id"):
                raise ValueError("dpo: each preference must reference canonical fact_id")
    print(f"OK {stage}: {len(rows_train)} train, {len(rows_val)} validation")


def validate_eval():
    _, source_hash = check_source()
    load_snapshot()
    path = ROOT / "data/eval/geography_eval.jsonl"
    records = load(path)
    ids = [row.get("id") for row in records]
    if any(row.get("training_use") is not False for row in records):
        raise ValueError("eval: each row must have training_use=false")
    if len(set(ids)) != len(ids):
        raise ValueError("eval: duplicate IDs")
    eval_meta = manifest("eval")
    if eval_meta.get("knowledge_manifest_sha256") != wiki_sha256(KNOWLEDGE / "manifest.json"):
        raise ValueError("eval: Wikipedia snapshot fingerprint mismatch")
    if any(not isinstance(row.get("prompt"),list) for row in records):
        raise ValueError("eval: each prompt must be conversational message list")
    for row in records:
        if not row.get("expected_answer") and not row.get("expected_answers"):
            raise ValueError("eval: each record needs expected answer(s)")
        if row.get("canonical_source_sha256") not in (None,source_hash):
            raise ValueError("eval: source fingerprint mismatch")
    prompts = {normalized_prompt(row) for row in records}
    for stage in ("sft","dpo"):
        for split in ("train","validation"):
            path2 = ROOT / f"data/{stage}/{split}.jsonl"
            if path2.is_file() and prompts & {normalized_prompt(row) for row in load(path2)}:
                raise ValueError(f"eval prompt leakage into {stage}/{split}")
    print(f"OK eval: {len(records)} held-out questions")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage",choices=("base","sft","dpo","eval","all"))
    args = ap.parse_args()
    if args.stage == "all":
        check_source()
    if args.stage in ("base","all"):
        validate_base()
    if args.stage in ("sft","all"):
        validate_stage("sft")
    if args.stage in ("dpo","all"):
        validate_stage("dpo")
    if args.stage in ("eval","all"):
        validate_eval()
    print("Geography dataset validation passed")


if __name__=="__main__":
    main()
