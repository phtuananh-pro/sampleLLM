#!/usr/bin/env python3
"""Validate a reviewed Wikidata geography source before any training-data generation.

This command is intentionally standard-library-only. It validates structure,
uniqueness and byte provenance; it cannot establish that a Wikidata claim is
factually correct. Review politically disputed and multi-capital cases by hand.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = ROOT / "geography/source/countries.jsonl"
DEFAULT_PROVENANCE = ROOT / "geography/source/provenance.json"
QID = re.compile(r"Q[1-9][0-9]*\Z")
ISO = re.compile(r"[A-Z]{2}\Z")
HEX_SHA = re.compile(r"[0-9a-f]{64}\Z")
REQUIRED = {"wikidata_id", "iso_alpha2", "name", "capitals", "continents"}
OPTIONAL = {"capital_note"}


def nonblank(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def checked_qid(value: Any, where: str) -> str:
    if not isinstance(value, str) or not QID.fullmatch(value):
        raise ValueError(f"{where}: expected a Wikidata Q-ID such as Q408")
    return value


def validate_record(record: Any, line: int) -> dict[str, Any]:
    where = f"line {line}"
    if not isinstance(record, dict):
        raise ValueError(f"{where}: expected an object")
    unknown = set(record) - REQUIRED - OPTIONAL
    missing = REQUIRED - set(record)
    if missing or unknown:
        raise ValueError(f"{where}: missing fields {sorted(missing)}, unknown fields {sorted(unknown)}")
    checked_qid(record["wikidata_id"], where)
    code = record["iso_alpha2"]
    if not isinstance(code, str) or not ISO.fullmatch(code):
        raise ValueError(f"{where}: invalid ISO alpha-2 code {code!r}")
    if not nonblank(record["name"]):
        raise ValueError(f"{where}: name must be nonblank")
    if record["name"].startswith("Q") and record["name"][1:].isdigit():
        raise ValueError(f"{where}: unresolved country label; review Wikidata candidate")
    capitals = record["capitals"]
    if not isinstance(capitals, list):
        raise ValueError(f"{where}: capitals must be a list")
    if not capitals and not nonblank(record.get("capital_note")):
        raise ValueError(f"{where}: no capital requires capital_note")
    if "capital_note" in record and not nonblank(record["capital_note"]):
        raise ValueError(f"{where}: capital_note must be nonblank when provided")
    if "capital_note" in record and "REVIEW REQUIRED" in record["capital_note"].upper():
        raise ValueError(f"{where}: unresolved capital_note candidate; review before freezing")
    seen_capitals: set[str] = set()
    for item in capitals:
        if not isinstance(item, dict) or set(item) != {"wikidata_id", "name"}:
            raise ValueError(f"{where}: each capital requires exactly wikidata_id and name")
        qid = checked_qid(item["wikidata_id"], f"{where} capital")
        if not nonblank(item["name"]):
            raise ValueError(f"{where}: capital name must be nonblank")
        if item["name"].startswith("Q") and item["name"][1:].isdigit():
            raise ValueError(f"{where}: unresolved capital label")
        if qid in seen_capitals:
            raise ValueError(f"{where}: duplicate capital {qid}")
        seen_capitals.add(qid)
    continents = record["continents"]
    if not isinstance(continents, list) or not continents or any(not nonblank(v) for v in continents):
        raise ValueError(f"{where}: continents must be a nonempty list of names")
    if any(label.startswith("Q") and label[1:].isdigit() for label in continents):
        raise ValueError(f"{where}: unresolved continent label")
    if len(continents) != len(set(continents)):
        raise ValueError(f"{where}: duplicate continent")
    return record


def validate_source(path: Path) -> tuple[int, str]:
    """Return record count and SHA-256; fail on invalid or unsorted canonical rows."""

    if not path.is_file():
        raise FileNotFoundError(f"Missing canonical source: {path}. See geography/source/README.md")
    seen_qids: set[str] = set()
    seen_iso: set[str] = set()
    prior_code = ""
    count = 0
    with path.open(encoding="utf-8-sig") as handle:
        for line, raw in enumerate(handle, 1):
            if not raw.strip():
                raise ValueError(f"line {line}: blank lines are not allowed")
            try:
                record = validate_record(json.loads(raw), line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"line {line}: invalid JSON ({exc.msg})") from exc
            qid, code = record["wikidata_id"], record["iso_alpha2"]
            if qid in seen_qids or code in seen_iso:
                raise ValueError(f"line {line}: duplicate country Q-ID or ISO code: {qid}/{code}")
            if code <= prior_code:
                raise ValueError(f"line {line}: records must be sorted ascending by ISO code")
            seen_qids.add(qid)
            seen_iso.add(code)
            prior_code = code
            count += 1
    if not count:
        raise ValueError("Canonical source is empty")
    return count, hashlib.sha256(path.read_bytes()).hexdigest()


def validate_provenance(path: Path, expected_hash: str) -> None:
    if not path.is_file():
        raise FileNotFoundError(f"Missing provenance manifest: {path}")
    try:
        meta = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid provenance JSON: {exc.msg}") from exc
    if not isinstance(meta, dict):
        raise ValueError("Provenance manifest must be an object")
    for field in ("dataset", "license", "retrieved_at_utc", "source_revision", "query", "scope", "scope_verification", "content_sha256", "notes"):
        if not nonblank(meta.get(field)):
            raise ValueError(f"Provenance requires nonblank {field}")
    if any("REVIEW REQUIRED" in meta.get(field, "").upper() for field in ("source_revision", "scope_verification", "notes")):
        raise ValueError("Provenance still contains unresolved candidate review markers")
    if meta["dataset"] != "Wikidata" or meta["license"] != "CC0-1.0":
        raise ValueError("Canonical source must declare Wikidata / CC0-1.0")
    if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", meta["retrieved_at_utc"]):
        raise ValueError("retrieved_at_utc must be actual UTC timestamp YYYY-MM-DDTHH:MM:SSZ")
    if not HEX_SHA.fullmatch(meta["content_sha256"]) or meta["content_sha256"] != expected_hash:
        raise ValueError("Provenance content SHA-256 does not match canonical source bytes")


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate canonical country facts and provenance")
    parser.add_argument("--file", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--provenance", type=Path, default=DEFAULT_PROVENANCE)
    parser.add_argument("--skip-provenance", action="store_true", help="use while preparing provenance.json")
    parser.add_argument("--print-sha256", action="store_true")
    args = parser.parse_args()
    count, digest = validate_source(args.file)
    if not args.skip_provenance:
        validate_provenance(args.provenance, digest)
    print(f"Canonical geography source: {count} countries; schema and unique ISO/Q-IDs OK")
    if args.print_sha256 or args.skip_provenance:
        print(f"SHA-256: {digest}")
    print("Provenance: checked" if not args.skip_provenance else "Provenance: skipped by request")
    print("Note: structural validation does not verify facts or scope membership")


if __name__ == "__main__":
    main()
