#!/usr/bin/env python3
"""Validate generated datasets without requiring learned checkpoints."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.constants import EOS_TOKEN

try:
    from guide_dataset import bundle_fingerprint, load_base, load_eval, load_posttraining, validate_bundle
except ModuleNotFoundError:
    from scripts.guide_dataset import bundle_fingerprint, load_base, load_eval, load_posttraining, validate_bundle


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def rows(path: Path) -> list[dict[str, Any]]:
    require(path.is_file(), f"missing dataset file: {path}")
    result: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as error:
                raise AssertionError(f"{path}:{line_number}: invalid JSON: {error.msg}") from error
            require(isinstance(value, dict), f"{path}:{line_number}: expected an object")
            result.append(value)
    require(result, f"dataset is empty: {path}")
    return result


def normalized_prompt(record: dict[str, Any]) -> str:
    prompt = record.get("prompt")
    return json.dumps(prompt, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def validate_messages(value: Any, path: str, *, allowed_roles: set[str]) -> None:
    require(isinstance(value, list) and value, f"{path}: messages must be a non-empty list")
    for index, message in enumerate(value):
        require(isinstance(message, dict), f"{path}: message {index} must be an object")
        require(message.get("role") in allowed_roles, f"{path}: unsupported role at message {index}")
        require(
            isinstance(message.get("content"), str) and message["content"].strip(),
            f"{path}: empty content at message {index}",
        )


def validate_sft_records(data: list[dict[str, Any]], source: str) -> list[dict[str, Any]]:
    ids: set[str] = set()
    for index, record in enumerate(data):
        location = f"{source}:{index + 1}"
        identifier = record.get("id")
        require(isinstance(identifier, str) and identifier, f"{location}: missing id")
        require(identifier not in ids, f"{location}: duplicate id {identifier}")
        ids.add(identifier)
        validate_messages(record.get("prompt"), location, allowed_roles={"system", "user", "assistant"})
        validate_messages(record.get("completion"), location, allowed_roles={"assistant"})
        require(record["completion"][-1]["role"] == "assistant", f"{location}: completion must end with assistant")
        require(record["prompt"][-1]["role"] != "assistant", f"{location}: prompt must not end with assistant")
    return data


def validate_sft_file(path: Path) -> list[dict[str, Any]]:
    return validate_sft_records(rows(path), str(path))


def validate_dpo_records(data: list[dict[str, Any]], source: str) -> list[dict[str, Any]]:
    ids: set[str] = set()
    for index, record in enumerate(data):
        location = f"{source}:{index + 1}"
        identifier = record.get("id")
        require(isinstance(identifier, str) and identifier, f"{location}: missing id")
        require(identifier not in ids, f"{location}: duplicate id {identifier}")
        ids.add(identifier)
        validate_messages(record.get("prompt"), location, allowed_roles={"system", "user", "assistant"})
        validate_messages(record.get("chosen"), location, allowed_roles={"assistant"})
        validate_messages(record.get("rejected"), location, allowed_roles={"assistant"})
        require(record["chosen"] != record["rejected"], f"{location}: chosen == rejected")
        require(record["prompt"][-1]["role"] != "assistant", f"{location}: prompt must not end with assistant")
    return data


def validate_dpo_file(path: Path) -> list[dict[str, Any]]:
    return validate_dpo_records(rows(path), str(path))


def _json(path: Path) -> dict[str, Any]:
    require(path.is_file(), f"missing manifest: {path}")
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise AssertionError(f"invalid manifest {path}: {error.msg}") from error
    require(isinstance(value, dict), f"manifest must be an object: {path}")
    return value


def _content_hashes(path: Path) -> set[str]:
    result: set[str] = set()
    for record in rows(path):
        value = record.get("content_sha256")
        if value:
            result.add(value)
        else:
            text = (record.get("text") or "").strip()
            result.add(hashlib.sha256(text.encode("utf-8")).hexdigest())
    return result


def validate_base(base: Path | None = None) -> None:
    base = base or (ROOT / "data/base")
    guide_bundle = load_base() if base == (ROOT / "data/base") else None
    manifest = _json(base / "dataset_manifest.json")
    train_path, validation_path = base / "train.txt", base / "validation.txt"
    require(train_path.is_file() and train_path.read_text(encoding="utf-8").strip(), "base train is empty")
    require(validation_path.is_file() and validation_path.read_text(encoding="utf-8").strip(), "base validation is empty")
    train = train_path.read_text(encoding="utf-8")
    validation = validation_path.read_text(encoding="utf-8")
    train_boundaries = train.count(EOS_TOKEN)
    validation_boundaries = validation.count(EOS_TOKEN)
    require(
        train_boundaries > 0,
        f"Base training corpus contains no explicit EOS document boundaries. Expected logical documents to be serialized as <document text>{EOS_TOKEN}",
    )
    require(
        validation_boundaries > 0,
        f"Base validation corpus contains no explicit EOS document boundaries. Expected logical documents to be serialized as <document text>{EOS_TOKEN}",
    )
    require(
        manifest.get("document_boundary_token") == EOS_TOKEN,
        "base manifest must declare the EOS document boundary token",
    )
    require(manifest.get("eos_inserted_per_document") is True, "base manifest must enable per-document EOS insertion")
    require(manifest.get("bos_inserted_per_document") is False, "base manifest must declare no per-document BOS insertion")
    require(manifest.get("train_document_boundaries") == train_boundaries, "base train EOS boundary count mismatch")
    require(manifest.get("validation_document_boundaries") == validation_boundaries, "base validation EOS boundary count mismatch")
    require(manifest.get("validation_source") == "fineweb-edu-only", "base validation must be FineWeb-only")
    require(manifest.get("fineweb_dataset") == "HuggingFaceFW/fineweb-edu", "base FineWeb provenance missing")
    require(manifest.get("accounting_tokenizer_fingerprint"), "base accounting tokenizer fingerprint missing")
    if guide_bundle is not None:
        require(manifest.get("guide_bundle_fingerprint") == bundle_fingerprint(), "base guide bundle provenance missing")
        require(manifest.get("guide_unique_documents") == guide_bundle.train_count, "base guide train count mismatch")
        require(manifest.get("guide_validation_documents") == guide_bundle.validation_count, "base guide validation count mismatch")
    share = float(manifest.get("realized_guide_share", 0))
    require(0 < share < 0.2, f"base guide share is implausible: {share:.3f}")
    public_train = base / "public/fineweb_train.jsonl"
    public_validation = base / "public/fineweb_validation.jsonl"
    if public_train.is_file() and public_validation.is_file():
        overlap = _content_hashes(public_train) & _content_hashes(public_validation)
        if manifest.get("partition"):
            require(not overlap, "FineWeb train/validation documents overlap")
        elif overlap:
            # Legacy data prepared before the disjoint partition fix remains
            # readable so a long-running experiment can finish.  New builds
            # carry the partition marker and fail hard above.
            print("WARNING base: legacy FineWeb manifest has overlapping train/validation documents; rebuild with --force")
    print(
        f"OK base: {manifest.get('fineweb_train_tokens', 0):,} FineWeb tokens, "
        f"{manifest.get('guide_realized_tokens', 0):,} guide tokens ({share:.1%}), "
        f"{train_boundaries} train/{validation_boundaries} validation EOS boundaries"
    )


def validate_post(stage: str) -> None:
    base = ROOT / "data" / stage
    validator = validate_sft_file if stage == "sft" else validate_dpo_file
    guide_bundle = load_posttraining(stage)
    guide_rows = list(guide_bundle.train) + list(guide_bundle.validation)
    if stage == "sft":
        validate_sft_records(guide_rows, str(guide_bundle.train_path.parent))
    else:
        validate_dpo_records(guide_rows, str(guide_bundle.train_path.parent))
    manifest = _json(base / "dataset_manifest.json")
    expected_public_train = int(manifest.get("public_train", manifest.get("public_train_records", 0)))
    expected_public_validation = int(
        manifest.get("public_validation", manifest.get("public_validation_records", 0))
    )
    public_train_path = base / "public/train.jsonl"
    public_validation_path = base / "public/validation.jsonl"
    if expected_public_train:
        public_train = validator(public_train_path)
    else:
        # A guide-only run intentionally ignores any stale public cache.
        public_train = []
    if expected_public_validation:
        public_validation = validator(public_validation_path)
    else:
        public_validation = []
    train = validator(base / "train.jsonl")
    validation = validator(base / "validation.jsonl")

    expected_bundle_fingerprint = bundle_fingerprint("sft") if stage == "sft" else bundle_fingerprint()
    require(manifest.get("guide_bundle_fingerprint") == expected_bundle_fingerprint, f"{stage}: guide bundle provenance missing")
    require(manifest.get("guide_bundle_source_stage") == guide_bundle.source_stage, f"{stage}: guide bundle source mismatch")
    guide_train_ids = {record["id"] for record in guide_bundle.train}
    guide_validation_ids = {record["id"] for record in guide_bundle.validation}
    final_guide_train = [record for record in train if record.get("source") == "frontier-models-guide"]
    final_guide_validation = [record for record in validation if record.get("source") == "frontier-models-guide"]
    guide_train_map = {record["id"]: record for record in guide_bundle.train}
    guide_validation_map = {record["id"]: record for record in guide_bundle.validation}
    for record in final_guide_train:
        require(record.get("id") in guide_train_ids, f"{stage}: unknown guide train record {record.get('id')}")
        require(record == guide_train_map[record["id"]], f"{stage}: guide train record was changed")
    for record in final_guide_validation:
        require(record.get("id") in guide_validation_ids, f"{stage}: unknown guide validation record {record.get('id')}")
        require(record == guide_validation_map[record["id"]], f"{stage}: guide validation record was changed")
    if stage == "sft":
        requested_guide = int(manifest.get("requested_guide_percent", -1))
        require(0 <= requested_guide <= 100, "sft: invalid requested guide percentage")
        require(manifest.get("requested_public_percent") == 100 - requested_guide, "sft: requested percentages must sum to 100")
        require(manifest.get("mix_unit") == "records", "sft: mixture percentage must be measured in records")
        public_train_map = {record["id"]: record for record in public_train}
        public_validation_map = {record["id"]: record for record in public_validation}
        for record in train:
            if record.get("source") in {"smol-smoltalk", "ultrafeedback_binarized"}:
                require(record.get("id") in public_train_map, f"sft: unknown public train record {record.get('id')}")
                require(record == public_train_map[record["id"]], f"sft: public train record was changed")
        for record in validation:
            if record.get("source") in {"smol-smoltalk", "ultrafeedback_binarized"}:
                require(record.get("id") in public_validation_map, f"sft: unknown public validation record {record.get('id')}")
                require(record == public_validation_map[record["id"]], f"sft: public validation record was changed")
    train_ids = {record["id"] for record in train}
    validation_ids = {record["id"] for record in validation}
    require(not train_ids & validation_ids, f"{stage}: train/validation IDs overlap")
    guide_count = sum(record.get("source") == "frontier-models-guide" for record in train)
    public_sources = {"smol-smoltalk", "ultrafeedback_binarized"}
    public_count = sum(record.get("source") in public_sources for record in train)
    require(guide_count + public_count == len(train), f"{stage}: unknown training source")
    require(manifest.get("train") == len(train), f"{stage}: manifest train total mismatch")
    require(manifest.get("validation") == len(validation), f"{stage}: manifest validation total mismatch")
    require(manifest.get("guide_train") == guide_count, f"{stage}: guide count mismatch")
    require(manifest.get("public_train") == public_count, f"{stage}: public count mismatch")
    guide_validation_count = sum(record.get("source") == "frontier-models-guide" for record in validation)
    public_validation_count = sum(record.get("source") in public_sources for record in validation)
    require(manifest.get("guide_validation") == guide_validation_count, f"{stage}: guide validation count mismatch")
    require(manifest.get("public_validation") == public_validation_count, f"{stage}: public validation count mismatch")
    realized = guide_count / max(1, len(train))
    if stage == "sft":
        require(abs(float(manifest.get("realized_guide_share", -1)) - realized) < 1e-9, f"{stage}: guide share mismatch")
        require(abs(float(manifest.get("realized_public_share", -1)) - public_count / max(1, len(train))) < 1e-9, f"{stage}: public share mismatch")
        require(abs(float(manifest.get("realized_guide_validation_share", -1)) - guide_validation_count / max(1, len(validation))) < 1e-9, f"{stage}: guide validation share mismatch")
    else:
        require(0.70 <= realized <= 0.90, f"{stage}: guide mixture is not dominant ({realized:.1%})")
        require(abs(float(manifest.get("realized_guide_share", -1)) - realized) < 1e-9, f"{stage}: guide share mismatch")
    all_ids = {record["id"] for record in (*guide_bundle.train, *guide_bundle.validation, *public_train, *public_validation)}
    require(len(all_ids) == len(guide_bundle.train) + len(guide_bundle.validation) + len(public_train) + len(public_validation), f"{stage}: component IDs overlap")
    print(
        f"OK {stage}: {len(train)} train ({guide_count} guide, {public_count} public), "
        f"{len(validation)} validation"
    )


def validate_eval() -> None:
    evaluation = list(load_eval())
    require(all(record.get("training_use") is False for record in evaluation), "eval must be held out")
    eval_ids = {record.get("id") for record in evaluation}
    eval_prompts = {normalized_prompt(record) for record in evaluation}
    require(len(eval_ids) == len(evaluation), "eval IDs must be unique")
    for stage, validator in (("sft", validate_sft_file), ("dpo", validate_dpo_file)):
        for path in (
            ROOT / "data" / stage / "train.jsonl",
            ROOT / "data" / stage / "validation.jsonl",
        ):
            if not path.is_file():
                continue
            records = validator(path)
            require(not eval_ids & {record.get("id") for record in records}, f"{path} contains an eval ID")
            require(not eval_prompts & {normalized_prompt(record) for record in records}, f"{path} contains an eval prompt")
    print(f"OK eval: {len(evaluation)} held-out prompts")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=["base", "sft", "dpo", "all"])
    args = parser.parse_args()
    # Stage-specific validation must remain usable when a diagnostic probe
    # intentionally replaces only one stage's authored split.  The full audit
    # is reserved for the explicit all-stage validation command.
    if args.stage == "all":
        validate_bundle()
    if args.stage in {"base", "all"}:
        validate_base()
    if args.stage in {"sft", "all"}:
        validate_post("sft")
    if args.stage in {"dpo", "all"}:
        validate_post("dpo")
        validate_eval()
    print("Dataset validation passed.")


if __name__ == "__main__":
    main()
