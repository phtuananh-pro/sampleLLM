#!/usr/bin/env python3
"""Stage-data checks for the future geography corpus; no dataset generation."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from geography.geography_generation.validate_geography_source import (
    DEFAULT_SOURCE, DEFAULT_PROVENANCE, validate_source, validate_provenance,
)
from src.data import validate_dpo_record, validate_sft_record
from scripts.wikipedia_knowledge import load_snapshot, KNOWLEDGE, sha256 as wiki_sha256
from scripts.world_datasets import resolve_countries, world_scope, load_stage

# Require an expected input file and fail early with a preparation hint.
def need(path):
    if not path.is_file():
        raise FileNotFoundError(
            f"Missing {path}. Commit and validate geography/source first, then generate stage datasets."
        )
    return path


# Read a nonempty JSONL dataset strictly; reject blank lines rather than silently dropping malformed records.
def load(path):
    rows = []
    for index, line in enumerate(need(path).read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            raise ValueError(f"{path}:{index}: unexpected empty line")
        rows.append(json.loads(line))
    if not rows:
        raise ValueError(f"Empty dataset: {path}")
    return rows


# FMg V.2: compute the exact SHA-256 fingerprint of a required input file.
def digest(path):
    return hashlib.sha256(need(path).read_bytes()).hexdigest()


# Read the generated manifest that describes one stage's dataset.
def manifest(stage):
    return json.loads(need(ROOT / f"data/{stage}/dataset_manifest.json").read_text(encoding="utf-8"))


# FMg V.2 (rights and provenance): validate the country index structure and verify its recorded content hash.
def check_source():
    n, hashval = validate_source(DEFAULT_SOURCE)
    validate_provenance(DEFAULT_PROVENANCE, hashval)
    return n, hashval


# Resolve the exact committed reference records for the selected country scope and training stage.
def _selected_rows(stage, selected):
    """Load the committed curated split rows for an exact provenance check."""
    return load_stage(ROOT / "geography/dataset", stage, selected)


# Reject missing or unexpected countries in a prepared dataset.
def _check_country_scope(rows, selected, where):
    actual = {row.get("country_code") for row in rows}
    if actual != set(selected):
        raise ValueError(f"{where}: country scope mismatch; expected={sorted(selected)}, actual={sorted(actual)}")


# FMg V.3-V.5: verify the CPT corpus, source/manifest hashes and country/split consistency before causal language-model training.
def validate_cpt(selected):
    _, source_hash = check_source()
    load_snapshot()
    base = ROOT / "data/cpt"
    m=json.loads(need(base/"dataset_manifest.json").read_text(encoding="utf-8"))
    if m.get("countries") != list(selected):
        raise ValueError(f"CPT manifest country scope mismatch: {m.get('countries')}")
    if m.get("canonical_source_sha256") != source_hash:
        raise ValueError("CPT canonical source mismatch")
    if m.get("knowledge_manifest_sha256") != wiki_sha256(KNOWLEDGE/"manifest.json"):
        raise ValueError("CPT Wikipedia snapshot mismatch")
    if m.get("wikipedia_generator_manifest_sha256") != digest(base/"wikipedia_manifest.json"):
        raise ValueError("CPT generator manifest mismatch")
    if m.get("wikipedia_repetitions") != 1 or m.get("fineweb_used") is not False:
        raise ValueError("CPT must use unique Wikipedia passages and no FineWeb")
    for split in ("train","validation"):
        corpus=need(base/f"{split}.txt")
        if not corpus.read_text(encoding="utf-8").strip():
            raise ValueError(f"CPT {split} corpus empty")
        if m.get(f"{split}_sha256") != digest(corpus):
            raise ValueError(f"CPT {split} text fingerprint mismatch")
        if m.get(f"wikipedia_{split}_sha256") != digest(base/f"wikipedia_{split}.jsonl"):
            raise ValueError(f"CPT {split} source fingerprint mismatch")
    train=load(base/"wikipedia_train.jsonl")
    validation=load(base/"wikipedia_validation.jsonl")
    _check_country_scope(train, selected, "CPT/train")
    _check_country_scope(validation, selected, "CPT/validation")
    curated = _selected_rows("cpt", selected)
    for split, records in (("train", train), ("validation", validation)):
        expected = {row["id"] for country_rows in curated.values() for row in country_rows if row["split"] == split}
        expected_rows = {r["id"]: r for rs in curated.values() for r in rs if r["split"] == split}
        if {row["id"]: row for row in records} != expected_rows or len(records) != len(expected_rows):
            raise ValueError(f"CPT {split}: prepared records differ from frozen source")
    if {row["id"] for row in train} & {row["id"] for row in validation}:
        raise ValueError("CPT paragraph ID leakage")
    print(f"OK CPT: {len(train)} train / {len(validation)} validation Wikipedia passages")


# Serialize the full structured prompt deterministically for equality and leakage checks.
def normalized_prompt(row):
    return json.dumps(row.get("prompt"),ensure_ascii=False,sort_keys=True,separators=(",",":"))


# FMg V.3 (deduplication): normalize Unicode, case and punctuation to compare question text across splits.
def normalized_question(row):
    text = row["prompt"][-1]["content"]
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold()))


# FMg V.3, V.6: validate France answer anchors, humor style and fact-group separation without treating structural checks as proof of semantic quality.
def validate_france_factual_sft(rows_train, rows_val):
    """Validate France v3/v4 factual anchors, style contract and fact-group holdout."""
    train = [r for r in rows_train if r["country_code"] == "FR"]
    val = [r for r in rows_val if r["country_code"] == "FR"]
    rows = train + val
    questions = [normalized_question(r) for r in rows]
    if len(set(questions)) != len(questions):
        raise ValueError("FR SFT: duplicate normalized question")
    if {r["fact_id"] for r in train} & {r["fact_id"] for r in val}:
        raise ValueError("FR SFT: fact-group leakage between splits")
    for row in rows:
        if (len(row["prompt"]) != 1 or len(row["completion"]) != 1
                or row["prompt"][0]["role"] != "user"
                or row["completion"][0]["role"] != "assistant"
                or not row.get("factual_answer", "").strip()):
            raise ValueError(f"FR SFT: expected factual single-turn record: {row['id']}")
        fact = row["factual_answer"]
        content = row["completion"][0]["content"]
        style = row.get("style")
        if style == "direct_factual":
            valid = content == fact
        elif style == "contextual_humor":
            valid = content.startswith(fact + " ") and bool(content[len(fact):].strip())
        else:
            valid = False
        if not valid:
            raise ValueError(f"FR SFT: invalid factual anchor or style: {row['id']}")


# FMg V.6 (preference data): verify France chosen/rejected structure, factual anchors and split isolation.
def validate_france_dpo(rows_train, rows_val):
    """Check preference structure and split isolation; semantic judgments remain human."""
    train = [r for r in rows_train if r["country_code"] == "FR"]
    val = [r for r in rows_val if r["country_code"] == "FR"]
    rows = train + val
    if not rows or not all(r.get("id", "").startswith("dpo-FR-v3-") for r in rows):
        return
    questions = [normalized_question(r) for r in rows]
    if len(set(questions)) != len(questions):
        raise ValueError("FR DPO: duplicate normalized question")
    if {r["fact_id"] for r in train} & {r["fact_id"] for r in val}:
        raise ValueError("FR DPO: fact-group leakage between splits")
    for row in rows:
        fact = row["factual_answer"]
        chosen = row["chosen"][0]["content"]
        rejected = row["rejected"][0]["content"]
        style = row["style"]
        if style == "factual_accuracy":
            valid = chosen == fact and rejected != fact
        elif style == "contextual_humor":
            valid = chosen.startswith(fact + " ") and rejected != chosen
        elif style == "avoid_forced_humor":
            valid = (chosen.startswith(fact + " ") and rejected.startswith(fact + " ")
                     and rejected != chosen)
        else:
            valid = False
        if not valid:
            raise ValueError(f"FR DPO: invalid preference structure: {row['id']}")


# FMg V.5-V.6: test the actual tokenizer/chat template against SFT/DPO examples, checking supervision, context length and termination tokens.
def validate_training_format(stage, records, tokenizer, context_length=512):
    if stage == "sft":
        from src.data import validate_sft_tokenization
        return validate_sft_tokenization(tokenizer, records, context_length)
    from src.infer import termination_token_ids
    end_ids = set(termination_token_ids(tokenizer))
    eot_id = tokenizer.convert_tokens_to_ids("<|im_end|>")
    for index, row in enumerate(records, 1):
        prompt = row["prompt"]
        completions = (row["completion"],) if stage == "sft" else (row["chosen"], row["rejected"])
        prompt_result = tokenizer.apply_chat_template(
            prompt, tokenize=True, add_generation_prompt=True, return_dict=True
        )
        prompt_ids = prompt_result["input_ids"] if hasattr(prompt_result, "keys") else prompt_result
        for completion in completions:
            result = tokenizer.apply_chat_template(
                prompt + completion, tokenize=True, add_generation_prompt=False, return_dict=True
            )
            ids = result["input_ids"] if hasattr(result, "keys") else result
            if ids[:len(prompt_ids)] != prompt_ids:
                mismatch = next((offset for offset, (left, right) in enumerate(zip(prompt_ids, ids)) if left != right), None)
                raise ValueError(
                    f"{stage}:{index} ({row.get('id')}): prompt tokenization is not a prefix of the completion sequence; "
                    f"prompt_len={len(prompt_ids)} full_len={len(ids)} first_mismatch={mismatch} "
                    f"prompt_token={prompt_ids[mismatch] if mismatch is not None else None} "
                    f"completion_token={ids[mismatch] if mismatch is not None else None}"
                )
            if len(ids) > context_length:
                raise ValueError(f"{stage}:{index}: prompt/completion would be truncated ({len(ids)} > {context_length})")
            if not ids or eot_id not in ids[len(prompt_ids):]:
                raise ValueError(f"{stage}:{index}: assistant end-of-turn token is absent from completion loss span")
            if not any(token_id in end_ids for token_id in ids[len(prompt_ids):]):
                raise ValueError(f"{stage}:{index}: no recognized termination token in completion")


# FMg V.3, V.6-V.7: validate stage metadata, record schema, provenance, splits and optional tokenization against the frozen dataset.
def validate_stage(stage, selected, tokenizer, context_length=512):
    _, source_hash = check_source()
    load_snapshot()
    base = ROOT / "data" / stage
    m = manifest(stage)
    if m.get("countries") != list(selected):
        raise ValueError(f"{stage} manifest country scope mismatch: {m.get('countries')}")
    rows_train = load(base / "train.jsonl")
    rows_val = load(base / "validation.jsonl")
    all_rows = rows_train + rows_val
    _check_country_scope(rows_train, selected, stage + "/train")
    _check_country_scope(rows_val, selected, stage + "/validation")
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
    curated = _selected_rows(stage, selected)
    # Smoke preparation intentionally retains only the first two train and one validation rows per country.
    if m.get("profile") == "test":
        curated = {code: ([r for r in rows if r["split"] == "train"][:2] +
                          [r for r in rows if r["split"] == "validation"][:1])
                   for code, rows in curated.items()}
    for split, records in (("train", rows_train), ("validation", rows_val)):
        expected = {row["id"] for country_rows in curated.values() for row in country_rows if row["split"] == split}
        expected_rows = {r["id"]: r for rs in curated.values() for r in rs if r["split"] == split}
        if {row["id"]: row for row in records} != expected_rows or len(records) != len(expected_rows):
            raise ValueError(f"{stage} {split}: prepared records differ from frozen source")
        path = base / f"{split}.jsonl"
        if m["files"][f"{stage}_{split}"]["sha256"] != digest(path):
            raise ValueError(f"{stage}/{split}: prepared file fingerprint mismatch")
    if world_scope(selected):
        if m.get("world_manifest_sha256") != digest(ROOT / "geography/dataset/world_v1/manifest.json"):
            raise ValueError(f"{stage}: frozen world manifest fingerprint mismatch")
        facts = lambda rows: {(r["country_code"], r["fact_id"]) for r in rows}
        if facts(rows_train) & facts(rows_val):
            raise ValueError(f"{stage}: fact leakage between splits")
    if stage == "sft" and "FR" in selected:
        validate_france_factual_sft(rows_train, rows_val)
    if stage == "dpo" and "FR" in selected:
        validate_france_dpo(rows_train, rows_val)
    sections = {row["section"] for country_rows in curated.values() for row in country_rows if row["split"] == "train"}
    subsections = {row.get("subsection", "") for country_rows in curated.values() for row in country_rows
                   if row["split"] == "train" and row.get("subsection")}
    actual_train = {row["id"]: row for row in rows_train}
    if {row["section"] for row in actual_train.values()} != sections:
        raise ValueError(f"{stage}: H2 section coverage mismatch")
    if {row.get("subsection", "") for row in actual_train.values() if row.get("subsection")} != subsections:
        raise ValueError(f"{stage}: H3 subsection coverage mismatch")
    validate_training_format(stage, all_rows, tokenizer, context_length)
    if stage == "dpo":
        # A style comparison must hold facts constant across chosen and rejected.
        for row in all_rows:
            if not row.get("fact_id"):
                raise ValueError("dpo: each preference must reference canonical fact_id")
    print(f"OK {stage}: {len(rows_train)} train, {len(rows_val)} validation")


# FMg V.7 (trustworthy evidence): check evaluation questions, source lineage and isolation from supervised training records.
def validate_eval(selected):
    _, source_hash = check_source()
    load_snapshot()
    path = ROOT / "data/eval/geography_eval.jsonl"
    records = load(path)
    _check_country_scope(records, selected, "eval")
    ids = [row.get("id") for row in records]
    if any(row.get("training_use") is not False for row in records):
        raise ValueError("eval: each row must have training_use=false")
    if len(set(ids)) != len(ids):
        raise ValueError("eval: duplicate IDs")
    eval_meta = manifest("eval")
    if eval_meta.get("countries") != list(selected):
        raise ValueError("eval manifest country scope mismatch")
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
    curated = _selected_rows("eval", selected)
    expected = {r["id"]: r for rs in curated.values() for r in rs}
    if {r["id"]: r for r in records} != expected or len(records) != len(expected):
        raise ValueError("eval: prepared records differ from frozen source")
    if eval_meta["files"]["eval"]["sha256"] != digest(path):
        raise ValueError("eval: prepared file fingerprint mismatch")
    if world_scope(selected):
        if eval_meta.get("world_manifest_sha256") != digest(ROOT / "geography/dataset/world_v1/manifest.json"):
            raise ValueError("eval: frozen world manifest fingerprint mismatch")
        held_questions = {normalized_question(r) for r in records}
        held_facts = {(r["country_code"], r["fact_id"]) for r in records if r["country_code"] != "FR"}
        for stage in ("sft", "dpo"):
            for split in ("train", "validation"):
                path2 = ROOT / f"data/{stage}/{split}.jsonl"
                if path2.is_file():
                    rows = load(path2)
                    if held_questions & {normalized_question(r) for r in rows}:
                        raise ValueError(f"eval: normalized prompt leakage into {stage}/{split}")
                    if held_facts & {(r["country_code"], r["fact_id"]) for r in rows}:
                        raise ValueError(f"eval: fact leakage into {stage}/{split}")
    print(f"OK eval: {len(records)} held-out questions")


# FMg V.3, V.7: check whether SFT training facts leak into DPO validation or vice versa for the complete-country corpus.
def validate_cross_stage(selected):
    if not world_scope(selected):
        return
    # Collect country/fact identifiers from one stage and split for set-intersection leakage checks.
    def facts(stage, split):
        return {(r["country_code"], r["fact_id"]) for r in load(ROOT / f"data/{stage}/{split}.jsonl")}
    if facts("sft", "train") & facts("dpo", "validation") or facts("dpo", "train") & facts("sft", "validation"):
        raise ValueError("SFT/DPO cross-stage train-validation fact leakage")
    print("OK cross-stage SFT/DPO fact isolation")


# Run requested validation gates; load the local pretrained tokenizer when available to check actual training sequences.
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage",choices=("cpt","sft","dpo","eval","all"))
    ap.add_argument("--countries",nargs="+",default=["FR","VN","US"])
    ap.add_argument("--context-length", type=int, default=512)
    args = ap.parse_args()
    selected = resolve_countries(args.countries)
    if args.context_length < 1:
        ap.error("--context-length must be positive")
    if args.stage in ("sft", "dpo", "all") or args.stage == "eval":
        from transformers import AutoTokenizer
        tokenizer_path = ROOT / "checkpoints/00_pretrained"
        if not tokenizer_path.is_dir():
            raise FileNotFoundError("Qwen tokenizer checkpoint missing; download pretrained checkpoint before validation")
        tokenizer = AutoTokenizer.from_pretrained(tokenizer_path, local_files_only=True)
    else:
        tokenizer = None
    if args.stage == "all":
        check_source()
    if args.stage in ("cpt","all"):
        validate_cpt(selected)
    if args.stage in ("sft","all"):
        validate_stage("sft",selected,tokenizer,args.context_length)
    if args.stage in ("dpo","all"):
        validate_stage("dpo",selected,tokenizer,args.context_length)
    if args.stage in ("eval","all"):
        validate_eval(selected)
    if args.stage == "all":
        validate_cross_stage(selected)
    print("Geography dataset validation passed")


if __name__=="__main__":
    main()
