"""Full geography evaluation: generation diagnostics and preference scoring, no training."""
from __future__ import annotations
import argparse
import csv
import json
import re
import statistics
from collections import Counter
from pathlib import Path

from .compare_stages import run_comparison, STAGES
from .data import load_jsonl
from .infer import load_for_inference
from .eval_dpo_probe import evaluate_rows, summarize_results
from .checkpoint_manifest import assert_same_tokenizer

# Split case-folded text into word-like units for a simple lexical metric, not model tokenization.
def tokens(text):
    return re.findall(r"\w+", text.casefold())

# FMg V.7: compare generated and reference text using exact match and multiset word overlap; token recall and F1 are proxies, not semantic judgments.
def lexical_scores(answer, reference):
    a, b = tokens(answer), tokens(reference)
    overlap = sum((Counter(a) & Counter(b)).values())
    return {
        "exact_match": bool(b) and a == b,
        "reference_token_recall": overlap / max(1, len(b)),
        "token_f1": 2 * overlap / max(1, len(a) + len(b)),
        "empty": not bool(a),
    }

# Average per-example lexical metrics, keeping the evaluated sample count visible.
def aggregate(rows):
    return {"count": len(rows), **{
        key: statistics.mean(float(r["scores"][key]) for r in rows)
        for key in ("exact_match", "reference_token_recall", "token_f1", "empty")
    }} if rows else {"count": 0}

# FMg V.7: compare trained stages on shared geography prompts and score preference pairs, writing local reports for inspecting behavior.
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--device", choices=["auto","cpu","cuda"], default="auto")
    p.add_argument("--output", default="reports/geography_eval")
    p.add_argument("--max-new-tokens", type=int, default=160)
    p.add_argument("--max-prompts", type=int, help="Optional smoke limit per generation dataset")
    args = p.parse_args()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    checkpoints = [Path("checkpoints") / folder for _, folder in STAGES]
    held = load_jsonl("data/eval/geography_eval.jsonl")
    val = load_jsonl("data/sft/validation.jsonl")
    selected = sorted({r["country_code"] for r in held})
    if set(selected) != {r["country_code"] for r in val}:
        raise ValueError("Evaluation and SFT country scopes differ")
    report = {"metric_note": "Lexical overlap is not factual accuracy or humor. Human review required.", "generation": {}}
    review = []
    for name, records in (("heldout", held), ("sft_validation", val)):
        if name == "sft_validation":
            records = [{**r, "training_use":False, "reference_answer":r.get("factual_answer") or "\n".join(m["content"] for m in r["completion"])} for r in records]
        # Temporary normalized input for the existing comparison runner.
        path = out / (name + "_input.jsonl")
        path.write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in records), encoding="utf-8")
        results = run_comparison(checkpoints, path, max_prompts=args.max_prompts, max_new_tokens=args.max_new_tokens, device=args.device)
        rows = []
        for result in results:
            r = result["record"]
            for stage, output in result["outputs"].items():
                row = {"id":r["id"], "country":r["country_code"], "section":r.get("section"), "stage":stage,
                       "prompt":r["prompt"], "reference":r["reference_answer"], "answer":output["text"],
                       "scores":lexical_scores(output["text"],r["reference_answer"]),
                       "stats":output["stats"], "evidence":r.get("evidence")}
                rows.append(row)
                review.append({"dataset":name, "id":row["id"], "country":row["country"], "stage":stage,
                    "question":r["prompt"][-1]["content"], "reference":row["reference"], "answer":row["answer"],
                    "evidence":json.dumps(row["evidence"],ensure_ascii=False),
                    "factual_accuracy_0_2":"", "humor_0_2":"", "relevance_0_2":"", "notes":""})
        report["generation"][name] = {"rows":rows, "summary":{
            stage: {"overall":aggregate([r for r in rows if r["stage"]==stage]),
                    "countries":{c:aggregate([r for r in rows if r["stage"]==stage and r["country"]==c]) for c in selected}}
            for stage,_ in STAGES}}
        print(name, json.dumps(report["generation"][name]["summary"],indent=2),flush=True)
        (out/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
    with (out/"human_review.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(review[0]))
        writer.writeheader()
        writer.writerows(review)
    rows=load_jsonl("data/dpo/validation.jsonl")
    if set(selected) != {r["country_code"] for r in rows}:
        raise ValueError("DPO validation country scope differs from evaluation")
    if args.max_prompts is not None:
        rows=rows[:args.max_prompts]
    assert_same_tokenizer(checkpoints[2],checkpoints[3])
    ref,tok,_=load_for_inference(checkpoints[2],args.device)
    policy,_,manifest=load_for_inference(checkpoints[3],args.device)
    ref.eval()
    policy.eval()
    beta=float(manifest["training_arguments"]["beta"])
    scored=evaluate_rows(ref,policy,tok,rows,beta)
    report["dpo_validation"]={"summary":summarize_results(scored),"countries":{
        c:summarize_results([s for r,s in zip(rows,scored) if r["country_code"]==c]) for c in selected},"rows":scored}
    (out/"report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2,default=str),encoding="utf-8")
    print("DPO validation:",json.dumps(report["dpo_validation"]["summary"],indent=2))
    print("Reports:",out)

if __name__=="__main__":
    main()
