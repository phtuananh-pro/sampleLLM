#!/usr/bin/env python3
"""Stage-local streaming collectors for Smol-SmolTalk and UltraFeedback."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from huggingface_hub import HfApi
from datasets import load_dataset
try:
    from .dataset_utils import atomic_json, write_jsonl
except ImportError:
    from dataset_utils import atomic_json, write_jsonl
ROOT=Path(__file__).resolve().parents[1]
SMOL="HuggingFaceTB/smol-smoltalk"; ULTRA="HuggingFaceH4/ultrafeedback_binarized"
SMOL_EXPECTED="f73fe85"; ULTRA_EXPECTED="3949bf5"
def revision(name, expected):
    sha=HfApi().dataset_info(name, revision="main").sha
    if expected and not sha.startswith(expected): raise RuntimeError(f"{name} moved to {sha}; review and pin intentionally")
    return sha
def smol_row(messages):
    if not isinstance(messages,list) or len(messages)<2 or messages[-1].get("role")!="assistant": return None
    prompt=messages[:-1]; answer=messages[-1].get("content","").strip()
    if not prompt or not answer: return None
    return {"prompt":prompt,"completion":[{"role":"assistant","content":answer}],"source":"smol-smoltalk"}
def ultra_row(row):
    chosen,rejected=row.get("chosen"),row.get("rejected")
    if not isinstance(chosen,list) or not isinstance(rejected,list) or len(chosen)<2 or len(rejected)<2: return None
    if chosen[:-1]!=rejected[:-1] or chosen[-1].get("role")!="assistant" or rejected[-1].get("role")!="assistant": return None
    ca=(chosen[-1].get("content") or "").strip(); ra=(rejected[-1].get("content") or "").strip()
    if not ca or not ra or ca.casefold()==ra.casefold(): return None
    return {"prompt":chosen[:-1],"chosen":[{"role":"assistant","content":ca}],"rejected":[{"role":"assistant","content":ra}],"source":"ultrafeedback_binarized","score_chosen":row.get("score_chosen"),"score_rejected":row.get("score_rejected")}
def collect(name,split,n,seed,convert,revision):
    stream=load_dataset(name,split=split,streaming=True,revision=revision).shuffle(seed=seed,buffer_size=128 if n<100 else 5000); rows=[]
    for row in stream:
        item=convert(row.get("messages") if name==SMOL else row)
        if item:
            item["id"]=f"{'smol' if name==SMOL else 'ultra'}-{split}-{len(rows):06d}"; rows.append(item)
        if len(rows)>=n: break
    if len(rows)<n: print(f"Warning: requested {n}, collected {len(rows)} from {name}")
    return rows
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("stage",choices=["sft","dpo"]); ap.add_argument("--profile",choices=["full","test"],default="full"); ap.add_argument("--seed",type=int,default=42); ap.add_argument("--train-count",type=int); ap.add_argument("--validation-count",type=int); ap.add_argument("--force",action="store_true"); args=ap.parse_args()
    if args.stage=="sft":
        train_n,val_n=(1500,100) if args.profile=="full" else (12,4); train_n=args.train_count or train_n; val_n=args.validation_count or val_n; name,exp,split,valsplit=SMOL,SMOL_EXPECTED,"train","test"; out=ROOT/"data/sft/public"; rev=revision(name,exp)
        expected={"dataset":name,"revision":rev,"seed":args.seed,"profile":args.profile,"train":train_n,"validation":val_n}
        if not args.force and (out/"source_manifest.json").is_file() and (out/"train.jsonl").is_file() and (out/"validation.jsonl").is_file() and all(json.loads((out/"source_manifest.json").read_text(encoding="utf-8")).get(k)==v for k,v in expected.items()): print("Reusing valid SFT public data"); return
        train=collect(name,split,train_n,args.seed,smol_row,rev); val=collect(name,valsplit,val_n,args.seed+1,smol_row,rev)
    else:
        train_n,val_n=(500,50) if args.profile=="full" else (12,4); train_n=args.train_count or train_n; val_n=args.validation_count or val_n; name,exp,split,valsplit=ULTRA,ULTRA_EXPECTED,"train_prefs","test_prefs"; out=ROOT/"data/dpo/public"; rev=revision(name,exp)
        expected={"dataset":name,"revision":rev,"seed":args.seed,"profile":args.profile,"train":train_n,"validation":val_n}
        if not args.force and (out/"source_manifest.json").is_file() and (out/"train.jsonl").is_file() and (out/"validation.jsonl").is_file() and all(json.loads((out/"source_manifest.json").read_text(encoding="utf-8")).get(k)==v for k,v in expected.items()): print("Reusing valid DPO public data"); return
        train=collect(name,split,train_n,args.seed,ultra_row,rev); val=collect(name,valsplit,val_n,args.seed+1,ultra_row,rev)
    write_jsonl(out/"train.jsonl",train); write_jsonl(out/"validation.jsonl",val); atomic_json(out/"source_manifest.json",{"dataset":name,"revision":rev,"seed":args.seed,"profile":args.profile,"train":len(train),"validation":len(val)})
    print(f"{args.stage} public: {len(train)} train, {len(val)} validation")
if __name__=="__main__": main()
