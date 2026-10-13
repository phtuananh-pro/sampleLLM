#!/usr/bin/env python3
"""Create tiny smoke slices from the new stage-specific generated datasets."""
from pathlib import Path
import json
import sys
import argparse

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.constants import EOS_TOKEN
try:
    from guide_dataset import eval_path
except ModuleNotFoundError:
    from scripts.guide_dataset import eval_path
OUT=ROOT/"data/smoke"
def read(path):
    with path.open(encoding="utf-8") as h:
        return [json.loads(x) for x in h if x.strip()]
def slice_at_eos(text, limit):
    """Keep only complete logical documents in a smoke corpus slice."""
    if len(text) <= limit:
        return text
    end = text.rfind(EOS_TOKEN, 0, limit)
    return text[: end + len(EOS_TOKEN)] if end >= 0 else text[:limit]
def main():
    global OUT
    parser = argparse.ArgumentParser(description="Create tiny smoke slices from prepared stage mixtures")
    parser.add_argument("--output", default=str(OUT))
    args = parser.parse_args()
    OUT = Path(args.output)
    required=[ROOT/"data/base/train.txt",ROOT/"data/base/validation.txt",ROOT/"data/sft/train.jsonl",ROOT/"data/dpo/train.jsonl",eval_path()]
    missing=[str(p) for p in required if not p.is_file()]
    if missing: raise SystemExit("Prepare base, SFT, and DPO test data first: "+", ".join(missing))
    OUT.mkdir(parents=True,exist_ok=True)
    for source,target,limit in [(ROOT/"data/base/train.txt",OUT/"pretrain_train.txt",60000),(ROOT/"data/base/validation.txt",OUT/"pretrain_validation.txt",12000)]:
        target.write_text(slice_at_eos(source.read_text(encoding="utf-8"), limit),encoding="utf-8")
    for stage in ("sft","dpo"):
        rows=read(ROOT/f"data/{stage}/train.jsonl"); val=read(ROOT/f"data/{stage}/validation.jsonl")
        (OUT/f"{stage}_train.jsonl").write_text("\n".join(json.dumps(r,ensure_ascii=False) for r in rows[:4])+"\n",encoding="utf-8")
        (OUT/f"{stage}_validation.jsonl").write_text("\n".join(json.dumps(r,ensure_ascii=False) for r in val[:2])+"\n",encoding="utf-8")
    (OUT/"eval.jsonl").write_text(json.dumps(read(eval_path())[0],ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"Smoke data prepared in {OUT.relative_to(ROOT)}")
if __name__=="__main__": main()
