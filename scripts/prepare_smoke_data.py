#!/usr/bin/env python3
"""Copy bounded prepared geography splits for the three-stage CPU smoke test."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.constants import EOS_TOKEN

def read(path):
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}. Generate geography datasets first.")
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]

def slice_at_eos(text, limit):
    if len(text) <= limit:
        return text
    end = text.rfind(EOS_TOKEN, 0, limit)
    if end < 0:
        raise ValueError("Smoke corpus lacks a complete EOS-delimited document")
    return text[:end + len(EOS_TOKEN)] + "\n"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="data/smoke")
    args = ap.parse_args()
    output = Path(args.output)
    names = ["data/base/train.txt","data/base/validation.txt","data/sft/train.jsonl","data/sft/validation.jsonl","data/dpo/train.jsonl","data/dpo/validation.jsonl","data/eval/geography_eval.jsonl"]
    missing = [name for name in names if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("Generate and validate geography datasets before smoke tests: " + ", ".join(missing))
    output.mkdir(parents=True, exist_ok=True)
    for name, target, limit in [("train.txt","pretrain_train.txt",60000),("validation.txt","pretrain_validation.txt",12000)]:
        text = (ROOT / "data/base" / name).read_text(encoding="utf-8")
        (output / target).write_text(slice_at_eos(text, limit), encoding="utf-8")
    for stage in ("sft","dpo"):
        for split, n in (("train",4),("validation",2)):
            rows = read(ROOT / f"data/{stage}/{split}.jsonl")
            (output / f"{stage}_{split}.jsonl").write_text("".join(json.dumps(row,ensure_ascii=False)+"\n" for row in rows[:n]),encoding="utf-8")
    evaluation = read(ROOT / "data/eval/geography_eval.jsonl")
    (output / "eval.jsonl").write_text(json.dumps(evaluation[0],ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"Prepared smoke data: {output}")

if __name__=="__main__":
    main()
