"""Shared deterministic helpers for public-data preparation and mixing."""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.constants import EOS_TOKEN

MIXTURE_GENERATOR_VERSION = "guide-bundle-mix-v1"
BASE_MIXTURE_GENERATOR_VERSION = "guide-bundle-base-eos-v1"


def write_pretraining_document(handle: Any, text: str) -> bool:
    """Write one logical Base document with exactly one trailing EOS marker."""

    value = (text or "").strip()
    if not value:
        return False
    while value.endswith(EOS_TOKEN):
        value = value[: -len(EOS_TOKEN)].rstrip()
    if not value:
        return False
    handle.write(value)
    handle.write("\n")
    handle.write(EOS_TOKEN)
    handle.write("\n")
    return True


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
            count += 1
    return count


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def atomic_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def source_metadata(dataset: str, revision: str, **extra: Any) -> dict[str, Any]:
    return {"dataset": dataset, "revision": revision, **extra}


def valid_manifest(path: Path, expected: dict[str, Any]) -> bool:
    if not path.is_file():
        return False
    try:
        actual = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return all(actual.get(key) == value for key, value in expected.items())
