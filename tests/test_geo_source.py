"""Source-file contract: standard library only; no ML dependencies required."""

import hashlib
import json

import pytest

from geography.geography_generation.validate_geography_source import validate_provenance, validate_source


def sample(country_id="Q408", code="AU", capital="Canberra"):
    return {
        "wikidata_id": country_id,
        "iso_alpha2": code,
        "name": "Australia" if code == "AU" else "Brazil",
        "capitals": [{"wikidata_id": "Q3114" if code == "AU" else "Q2844", "name": capital}],
        "continents": ["Oceania" if code == "AU" else "South America"],
    }


def write(path, rows):
    path.write_text("".join(json.dumps(r, sort_keys=True) + "\n" for r in rows), encoding="utf-8")
    return path


def test_valid_country_source_and_sha(tmp_path):
    path = write(tmp_path / "countries.jsonl", [sample(), sample("Q155", "BR", "Brasilia")])
    count, digest = validate_source(path)
    assert count == 2
    assert digest == hashlib.sha256(path.read_bytes()).hexdigest()


def test_unsorted_or_duplicate_countries_rejected(tmp_path):
    path = tmp_path / "countries.jsonl"
    write(path, [sample("Q155", "BR", "Brasilia"), sample()])
    with pytest.raises(ValueError, match="sorted"):
        validate_source(path)
    write(path, [sample(), sample()])
    with pytest.raises(ValueError, match="duplicate"):
        validate_source(path)


def test_missing_capital_requires_explanation(tmp_path):
    path = tmp_path / "countries.jsonl"
    row = sample()
    row["capitals"] = []
    write(path, [row])
    with pytest.raises(ValueError, match="capital_note"):
        validate_source(path)
    row["capital_note"] = "No official capital"
    write(path, [row])
    assert validate_source(path)[0] == 1


def test_provenance_pins_exact_bytes(tmp_path):
    path = tmp_path / "provenance.json"
    meta = {
        "dataset": "Wikidata", "license": "CC0-1.0",
        "retrieved_at_utc": "2026-11-22T15:00:00Z", "source_revision": "snapshot",
        "query": "SELECT ...", "scope": "UN member states",
        "scope_verification": "UN membership", "content_sha256": "a" * 64,
        "notes": "reviewed",
    }
    path.write_text(json.dumps(meta), encoding="utf-8")
    validate_provenance(path, "a" * 64)
    with pytest.raises(ValueError, match="SHA"):
        validate_provenance(path, "b" * 64)
