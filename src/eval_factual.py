"""Read-only controlled Base -> CPT -> SFT evaluation, optionally including DPO.

Use the same native chat token IDs, reference prefixes and greedy decoding for
every model. Conditional reference likelihood and lexical overlap are diagnostic
signals, NOT automatic factual-accuracy scores. Review answers against evidence.
"""
from __future__ import annotations

import argparse
import csv
import gc
import hashlib
import json
import math
import statistics
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import torch

from .checkpoint_manifest import read_manifest, validate_lineage
from .data import load_jsonl, prepare_sft_tokenized_example, validate_sft_record
from .eval_geography import lexical_scores
from .infer import choose_device, termination_token_ids
from .model import load_checkpoint, training_dtype

STAGES = ("pretrained", "cpt", "sft")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fact_key(row):
    """Use the curated fact ID, not question wording, to group paraphrases."""
    if not row.get("fact_id") or not row.get("country_code"):
        raise ValueError("Expected curated country_code and fact_id on every SFT record")
    return f"{row['country_code']}:{row['fact_id']}"


def validate_records(train, validation):
    for row in train + validation:
        validate_sft_record(row)
        fact_key(row)
    train_prompts = {json.dumps(r["prompt"], sort_keys=True, ensure_ascii=False) for r in train}
    if any(json.dumps(r["prompt"], sort_keys=True, ensure_ascii=False) in train_prompts for r in validation):
        raise ValueError("Identical prompt present in training and validation")
    train_facts = {fact_key(r) for r in train}
    return train_facts


def summarize(outputs):
    """Pool token metrics by token count, not equally by answer length."""
    n = len(outputs)
    if not n:
        return {"examples": 0}
    count = sum(r["reference_tokens"] for r in outputs)
    nll = sum(r["reference_nll_sum"] for r in outputs) / count
    return {
        "examples": n,
        "reference_tokens": count,
        "reference_mean_nll": nll,
        "reference_perplexity": math.exp(nll) if nll < 700 else None,
        "reference_top1_accuracy": sum(r["reference_top1_correct"] for r in outputs) / count,
        "mean_eot_probability": statistics.mean(r["eot_probability"] for r in outputs),
        "eot_top1_rate": statistics.mean(r["eot_top1"] for r in outputs),
        "natural_eot_rate": statistics.mean(r["natural_eot"] for r in outputs),
        "other_stop_rate": statistics.mean(r["other_stop"] for r in outputs),
        "max_token_exhaustion_rate": statistics.mean(r["exhausted"] for r in outputs),
        "exact_text_match_rate": statistics.mean(r["lexical"]["exact_match"] for r in outputs),
        "mean_lexical_f1": statistics.mean(r["lexical"]["token_f1"] for r in outputs),
    }


@torch.inference_mode()
def evaluate_one(model, tokenizer, prepared, reference, max_new_tokens, settings):
    """Score reference completion up to EOT; generate from the question alone.

    Positions are shifted by one for causal prediction. The reference score
    excludes the EOT and any trailing template newline; EOT is scored
    separately at its true position. Any supervised thinking tokens in the
    completion are included; this is not an isolated fact-probability metric.
    """
    ids = prepared["full_ids"]
    start = len(prepared["prompt_ids"])
    end = prepared["assistant_end_position"]
    if end is None or end <= start or prepared["truncated"]:
        raise ValueError("Missing answer/EOT or truncated reference")
    if prepared["labels"][end] != prepared["assistant_end_id"]:
        raise ValueError("Reference EOT is not supervised")
    if start < 1 or prepared["labels"][start:end] != ids[start:end]:
        raise ValueError("Unexpected reference completion mask")
    device = model.device
    full = torch.tensor([ids[:end]], dtype=torch.long, device=device)
    logits = model(input_ids=full, attention_mask=torch.ones_like(full),
                   use_cache=False).logits[0, start-1:end].float()
    targets = torch.tensor(ids[start:end], dtype=torch.long, device=device)
    answer_logits, eot_logits = logits[:-1], logits[-1]
    losses = torch.nn.functional.cross_entropy(answer_logits, targets, reduction="none")
    target_argmax = answer_logits.argmax(dim=-1)
    eot_id = prepared["assistant_end_id"]
    eot_probability = float(eot_logits.softmax(dim=-1)[eot_id])
    eot_top1 = int(eot_logits.argmax()) == eot_id
    nll = float(losses.sum())
    correct = int((target_argmax == targets).sum())
    token_scores = [{"id": int(t), "nll": float(loss), "top1_id": int(pred)}
                    for t, loss, pred in zip(targets.tolist(), losses.tolist(),
                                             target_argmax.tolist())]
    del full, logits, answer_logits, eot_logits, targets, losses, target_argmax

    prompt = torch.tensor([prepared["prompt_ids"]], dtype=torch.long, device=device)
    output = model.generate(input_ids=prompt, attention_mask=torch.ones_like(prompt),
                            **settings)
    generated = output[0, prompt.shape[1]:].tolist()
    stop_ids = settings["eos_token_id"]
    stopped = bool(generated and generated[-1] in stop_ids)
    natural_eot = bool(stopped and generated[-1] == eot_id)
    text = tokenizer.decode(generated[:-1] if stopped else generated,
                            skip_special_tokens=True).strip()
    return {
        "answer": text, "generated_ids": generated,
        "natural_eot": natural_eot, "other_stop": stopped and not natural_eot,
        "exhausted": not stopped and len(generated) >= max_new_tokens,
        "reference_tokens": len(token_scores), "reference_nll_sum": nll,
        "reference_mean_nll": nll / len(token_scores),
        "reference_top1_correct": correct, "reference_token_scores": token_scores,
        "eot_probability": eot_probability, "eot_top1": eot_top1,
        "lexical": lexical_scores(text, reference),
    }


def make_summary(rows, stages=STAGES):
    groups = defaultdict(list)
    for row in rows:
        groups[row["fact_key"]].append(row)
    return {
        "overall": {stage: summarize([r["outputs"][stage] for r in rows])
                    for stage in stages},
        "fact_groups": [
            {"fact_key": key, "country": group[0]["country"],
             "reference": group[0]["reference"], "variants": len(group),
             "fact_seen_in_sft_train": group[0]["fact_seen_in_sft_train"],
             "stages": {stage: summarize([r["outputs"][stage] for r in group])
                        for stage in stages}}
            for key, group in sorted(groups.items())
        ],
    }


def main():
    from transformers import AutoTokenizer

    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--pretrained", default="checkpoints/00_pretrained")
    p.add_argument("--cpt", default="checkpoints/01_cpt")
    p.add_argument("--sft", default="checkpoints/02_sft")
    p.add_argument("--dpo", help="optional DPO checkpoint for post-DPO comparison")
    p.add_argument("--train-data", default="data/sft/train.jsonl")
    p.add_argument("--validation-data", default="data/sft/validation.jsonl")
    p.add_argument("--device", choices=("auto", "cuda", "cpu"), default="auto")
    p.add_argument("--max-new-tokens", type=int, default=128)
    p.add_argument("--max-examples", type=int)
    p.add_argument("--output", help="new report directory (refuses overwrite)")
    args = p.parse_args()
    if args.max_new_tokens < 1 or (args.max_examples is not None and args.max_examples < 1):
        p.error("limits must be positive")
    paths = [Path(args.pretrained), Path(args.cpt), Path(args.sft)]
    stages = STAGES + (("dpo",) if args.dpo else ())
    if args.dpo:
        paths.append(Path(args.dpo))
    validate_lineage(paths, allow_prefix=not args.dpo)
    manifests = [read_manifest(path) for path in paths]
    train, val = load_jsonl(args.train_data), load_jsonl(args.validation_data)
    train_facts = validate_records(train, val)
    train_hash, val_hash = digest(args.train_data), digest(args.validation_data)
    recorded_hash = manifests[2].get("dataset", {}).get("input_sha256")
    if recorded_hash != train_hash:
        raise ValueError("SFT training file differs from the checkpoint manifest")
    if args.max_examples is not None:
        val = val[:args.max_examples]
    tokenizer = AutoTokenizer.from_pretrained(paths[0], local_files_only=True)
    context = int(manifests[2]["training_arguments"]["context_length"])
    # Keep factual reference likelihood comparable across factual-only and
    # humorous SFT datasets. Natural generation still receives the same prompt.
    factual_rows = [
        {**r, "completion": [{"role": "assistant", "content": r["factual_answer"]}]}
        if r.get("factual_answer") else r for r in val
    ]
    prepared = [prepare_sft_tokenized_example(tokenizer, r, context) for r in factual_rows]
    rows = [{
        "id": r.get("id", str(i+1)), "country": r["country_code"],
        "section": r.get("section"), "fact_key": fact_key(r),
        "fact_seen_in_sft_train": fact_key(r) in train_facts,
        "prompt": r["prompt"], "reference": "\n".join(m["content"] for m in factual_rows[i]["completion"]),
        "style_reference": "\n".join(m["content"] for m in r["completion"]),
        "evidence": r.get("evidence"), "prompt_ids": prep["prompt_ids"],
        "reference_completion_ids": prep["completion_ids"], "outputs": {},
    } for i, (r, prep) in enumerate(zip(val, prepared))]
    if any(x["truncated"] or x["assistant_end_position"] is None for x in prepared):
        raise ValueError("Validation contains truncated or missing EOT examples")
    settings = dict(max_new_tokens=args.max_new_tokens, eos_token_id=termination_token_ids(tokenizer),
                    pad_token_id=tokenizer.pad_token_id, do_sample=False, num_beams=1,
                    min_new_tokens=0, length_penalty=1.0, early_stopping=False,
                    use_cache=True, repetition_penalty=1.0, no_repeat_ngram_size=0)
    device = choose_device(args.device)
    out = Path(args.output or f"reports/factual_eval_{datetime.now():%Y-%m-%d_%H-%M-%S_%f}")
    out.mkdir(parents=True, exist_ok=False)
    for stage, path in zip(stages, paths):
        print(f"Loading {stage}: {path}", flush=True)
        model = load_checkpoint(path, trainable=False, dtype=training_dtype(args.device)).to(device)
        model.eval()
        try:
            for i, (row, prep) in enumerate(zip(rows, prepared), 1):
                row["outputs"][stage] = evaluate_one(model, tokenizer, prep, row["reference"],
                                                      args.max_new_tokens, settings)
                print(f"{stage} {i}/{len(rows)}", flush=True)
        finally:
            del model
            gc.collect()
            if device.type == "cuda":
                torch.cuda.empty_cache()
    summary = make_summary(rows, stages)
    report = {
        "metric_note": "Teacher-forced reference likelihood uses the factual answer when available and measures conditional prediction, not factual knowledge. EOT probability after the bare fact is not a desired stopping target for humorous answers; natural EOT measures actual termination. Lexical overlap is not factual accuracy. Base chat performance also depends on instruction-following ability. Fact holdout is relative to SFT only, not CPT or original pretraining.",
        "train_data": str(args.train_data), "train_sha256": train_hash,
        "validation_data": str(args.validation_data), "validation_sha256": val_hash,
        "checkpoints": dict(zip(stages, map(str, paths))),
        "manifests": dict(zip(stages, manifests)),
        "format": "native chat, same token IDs for all stages; no added system message",
        "generation_settings": settings, "device": str(device),
        "summary": summary, "rows": rows,
    }
    (out / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    columns = ["id", "fact_key", "country", "fact_seen_in_sft_train", "question",
               "reference", "style_reference", "evidence"] + [
                   f"{stage}_{field}" for stage in stages
                   for field in ("answer", "reference_mean_nll", "eot_probability",
                                 "natural_eot", "factual_accuracy_0_2", "notes")]
    if args.dpo:
        columns += ["dpo_vs_sft_humor_preference", "dpo_humor_notes"]
    with (out / "human_review.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            entry = {k: row[k] for k in ("id", "fact_key", "country", "fact_seen_in_sft_train", "reference", "style_reference")}
            entry["question"] = "\n".join(m["content"] for m in row["prompt"])
            entry["evidence"] = json.dumps(row["evidence"], ensure_ascii=False)
            for stage in stages:
                for field in ("answer", "reference_mean_nll", "eot_probability", "natural_eot"):
                    entry[f"{stage}_{field}"] = row["outputs"][stage][field]
            writer.writerow(entry)
    lines = ["# Controlled factual evaluation (post-DPO)" if args.dpo else "# Controlled factual evaluation (pre-DPO)", "",
             report["metric_note"], "",
             f"- Questions: {len(rows)}; fact groups: {len(summary['fact_groups'])}",
             f"- SFT validation SHA-256: {val_hash}", "",
             "| Stage | Reference NLL | Token top-1 | EOT probability | Natural EOT | Lexical F1 |",
             "|---|---:|---:|---:|---:|---:|"]
    for stage, metrics in summary["overall"].items():
        lines.append(f"| {stage} | {metrics['reference_mean_nll']:.5f} | {metrics['reference_top1_accuracy']:.2%} | {metrics['mean_eot_probability']:.2%} | {metrics['natural_eot_rate']:.2%} | {metrics['mean_lexical_f1']:.3f} |")
    if args.dpo:
        lines += ["", "## DPO versus SFT", "", "Human review: humor preference -1=SFT, 0=tie, 1=DPO; assess factual accuracy separately. Lower exact-reference likelihood may reflect style changes, not factual regression."]
        for metric in ("reference_mean_nll", "reference_top1_accuracy", "natural_eot_rate", "mean_eot_probability", "mean_lexical_f1"):
            delta = summary["overall"]["dpo"][metric] - summary["overall"]["sft"][metric]
            lines.append(f"- {metric} delta (DPO minus SFT): {delta:+.5f}")
    lines += ["", "## Per-fact comparisons", "",
              "| Fact ID | Variants | Seen in SFT training | " + " | ".join(stage + " NLL" for stage in stages) + " |",
              "|---|---:|---|" + "---:|" * len(stages)]
    for group in summary["fact_groups"]:
        m = group["stages"]
        lines.append(f"| {group['fact_key']} | {group['variants']} | {group['fact_seen_in_sft_train']} | " + " | ".join(f"{m[stage]['reference_mean_nll']:.4f}" for stage in stages) + " |")
    lines += ["", "Review human_review.csv: 0=incorrect, 1=partial, 2=correct; blank=unreviewed.",
              "Do not treat lexical F1 or likelihood as human factual grades."]
    (out / "summary.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    print("\n".join(lines[:13]), flush=True)
    print(f"Reports: {out}", flush=True)


if __name__ == "__main__":
    main()
