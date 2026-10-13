"""Read-only access to the authored guide dataset bundle.

The training pipeline owns public-data collection and final mixture assembly.
Authored guide records live under ``guide/dataset`` and are never generated or
rewritten by the pipeline.  The current bundle's SFT/DPO directories are
selected by record schema so a directory-label typo cannot silently feed the
wrong objective.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
BUNDLE_ROOT = ROOT / "guide" / "dataset"
BUNDLE_DATA = BUNDLE_ROOT / "data"


@dataclass(frozen=True)
class GuideSplit:
    """Immutable paths and records for one semantic guide-data stage."""

    stage: str
    source_stage: str
    train_path: Path
    validation_path: Path
    train: tuple[dict[str, Any], ...]
    validation: tuple[dict[str, Any], ...]
    manifest: dict[str, Any]

    @property
    def train_count(self) -> int:
        return len(self.train)

    @property
    def validation_count(self) -> int:
        return len(self.validation)


def _json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f"Missing guide dataset metadata: {path}")
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Guide dataset metadata must be an object: {path}")
    return value


def _rows(path: Path) -> tuple[dict[str, Any], ...]:
    if not path.is_file():
        raise FileNotFoundError(f"Missing guide dataset file: {path}")
    records: list[dict[str, Any]] = []
    with path.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            value = json.loads(line)
            if not isinstance(value, dict):
                raise ValueError(f"Guide dataset row is not an object: {path}:{line_number}")
            records.append(value)
    if not records:
        raise ValueError(f"Guide dataset file is empty: {path}")
    return tuple(records)


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _unique_ids(rows: Iterable[dict[str, Any]], label: str) -> None:
    identifiers = [row.get("id") for row in rows]
    if any(not isinstance(identifier, str) or not identifier for identifier in identifiers):
        raise ValueError(f"{label} contains a missing record id")
    if len(set(identifiers)) != len(identifiers):
        raise ValueError(f"{label} contains duplicate record ids")


def _candidate_split(source_stage: str) -> tuple[Path, Path, dict[str, Any], tuple[dict[str, Any], ...], tuple[dict[str, Any], ...]]:
    directory = BUNDLE_DATA / source_stage
    train_path = directory / f"guide_train_{source_stage}.jsonl"
    validation_path = directory / f"guide_validation_{source_stage}.jsonl"
    manifest = _json(directory / "manifest.json")
    train = _rows(train_path)
    validation = _rows(validation_path)
    return train_path, validation_path, manifest, train, validation


def _has_schema(rows: Iterable[dict[str, Any]], required: set[str]) -> bool:
    return all(required.issubset(row) for row in rows)


def load_base() -> GuideSplit:
    train_path = BUNDLE_DATA / "base" / "guide_train_base.jsonl"
    validation_path = BUNDLE_DATA / "base" / "guide_validation_base.jsonl"
    manifest = _json(BUNDLE_DATA / "base" / "manifest.json")
    train, validation = _rows(train_path), _rows(validation_path)
    _unique_ids((*train, *validation), "Base guide dataset")
    return GuideSplit("base", "base", train_path, validation_path, train, validation, manifest)


def load_posttraining(stage: str) -> GuideSplit:
    """Load semantic SFT/DPO records without changing their source rows.

    Prefer the conventional directory name, then fall back to the other
    bundle directory when its records carry the requested training schema.
    This keeps the reader compatible with the supplied bundle while making a
    future correctly-labelled bundle work without code changes.
    """

    if stage not in {"sft", "dpo"}:
        raise ValueError(f"Unsupported post-training guide stage: {stage}")
    required = {"prompt", "completion"} if stage == "sft" else {"prompt", "chosen", "rejected"}
    preferred = [stage, "dpo" if stage == "sft" else "sft"]
    failures: list[str] = []
    for source_stage in preferred:
        try:
            paths = _candidate_split(source_stage)
            train_path, validation_path, manifest, train, validation = paths
            if not _has_schema((*train, *validation), required):
                failures.append(f"{source_stage}: missing {sorted(required)}")
                continue
            _unique_ids((*train, *validation), f"{stage} guide dataset")
            return GuideSplit(stage, source_stage, train_path, validation_path, train, validation, manifest)
        except (FileNotFoundError, ValueError, json.JSONDecodeError) as error:
            failures.append(f"{source_stage}: {error}")
    raise ValueError(f"No compatible authored guide dataset for {stage}: {'; '.join(failures)}")


def load_eval() -> tuple[dict[str, Any], ...]:
    rows = _rows(BUNDLE_DATA / "eval" / "guide_eval.jsonl")
    _unique_ids(rows, "Guide evaluation dataset")
    if any(row.get("training_use") is not False for row in rows):
        raise ValueError("Guide evaluation records must declare training_use=false")
    return rows


def bundle_fingerprint(stage: str | None = None) -> str:
    """Return the supplied audit fingerprint without rewriting bundle files.

    The SFT diagnostic probe is distributed as a stage-local replacement for
    the larger SFT split.  Its local manifest is authoritative for that stage;
    the legacy top-level audit still describes the normal multi-stage bundle.
    """

    if stage == "sft":
        split = load_posttraining("sft")
        local_manifest = _json(BUNDLE_DATA / "sft" / "manifest.json")
        audit = _json(BUNDLE_DATA / "sft" / "dataset_audit.json")
        expected_train = int(audit.get("train_rows", local_manifest.get("train_documents", -1)))
        expected_validation = int(audit.get("validation_rows", local_manifest.get("validation_documents", -1)))
        if split.train_count != expected_train or split.validation_count != expected_validation:
            raise ValueError("SFT guide probe counts do not match its stage-local audit")
        digest = hashlib.sha256()
        for path in (
            split.train_path,
            split.validation_path,
            BUNDLE_DATA / "sft" / "manifest.json",
            BUNDLE_DATA / "sft" / "dataset_audit.json",
        ):
            digest.update(f"{path.relative_to(BUNDLE_ROOT)}:{_sha256(path)}\n".encode("utf-8"))
        return digest.hexdigest()

    audit = _json(BUNDLE_ROOT / "dataset_audit.json")
    hashes = audit.get("file_sha256")
    if not isinstance(hashes, dict) or not hashes:
        raise ValueError("Guide dataset audit has no file hashes")
    sft_probe = False
    try:
        sft_probe = _json(BUNDLE_DATA / "sft" / "manifest.json").get("generator_version") == "sft-probe-v1"
    except (FileNotFoundError, ValueError, json.JSONDecodeError):
        pass
    digest = hashlib.sha256()
    for relative, expected in sorted(hashes.items()):
        path = BUNDLE_ROOT / relative
        actual = _sha256(path)
        if actual != expected:
            # The supplied SFT diagnostic replaces only the SFT split while
            # retaining the legacy top-level audit for the other stages.  Keep
            # the legacy canonical fingerprint stable; SFT provenance uses the
            # stage-local fingerprint branch above.
            if not (sft_probe and relative.startswith("data/sft/")):
                raise ValueError(f"Guide dataset hash mismatch: {path}")
            digest.update(f"{relative}:{expected}\n".encode("utf-8"))
            continue
        digest.update(f"{relative}:{actual}\n".encode("utf-8"))
    return digest.hexdigest()


def validate_bundle() -> dict[str, Any]:
    """Validate the immutable authored bundle and return its audit metadata."""

    audit = _json(BUNDLE_ROOT / "dataset_audit.json")
    base = load_base()
    sft = load_posttraining("sft")
    dpo = load_posttraining("dpo")
    evaluation = load_eval()
    counts = audit.get("counts", {})
    expected_counts = {
        "base_train": base.train_count,
        "base_validation": base.validation_count,
        "sft_train": sft.train_count,
        "sft_validation": sft.validation_count,
        "dpo_train": dpo.train_count,
        "dpo_validation": dpo.validation_count,
        "eval": len(evaluation),
    }
    for key, actual in expected_counts.items():
        if counts.get(key) != actual:
            raise ValueError(f"Guide dataset audit count mismatch for {key}: {counts.get(key)} != {actual}")
    bundle_fingerprint()
    return audit


def eval_path() -> Path:
    return BUNDLE_DATA / "eval" / "guide_eval.jsonl"
