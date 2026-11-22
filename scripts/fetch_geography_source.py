#!/usr/bin/env python3
"""Fetch Wikidata SPARQL candidates for human review (stdlib only).

This does NOT authorize automatic publication of the retrieved facts.
Candidates must be audited for UN membership, capitals, continents, historical
relations and missing fields before becoming the canonical geography source.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "geography/source"
ENDPOINT = "https://query.wikidata.org/sparql"
QUERY = """SELECT ?country ?countryLabel ?iso ?capital ?capitalLabel ?continent ?continentLabel
WHERE {
  ?country wdt:P463 wd:Q1065.
  ?country wdt:P297 ?iso.
  OPTIONAL { ?country wdt:P36 ?capital. }
  OPTIONAL { ?country wdt:P30 ?continent. }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
ORDER BY ?iso
"""


def qid(uri: str) -> str:
    value = str(uri).rsplit("/", 1)[-1]
    if not value.startswith("Q") or not value[1:].isdigit():
        raise ValueError(f"Not a Wikidata entity URI: {uri}")
    return value


def value(binding: dict, field: str) -> str:
    return str(binding.get(field, {}).get("value", "")).strip()


def candidate_rows(payload: dict) -> list[dict]:
    """Collapse SPARQL Cartesian products into one record per country Q-ID."""
    groups: dict[str, dict] = {}
    for binding in payload.get("results", {}).get("bindings", []):
        country_uri = value(binding, "country")
        if not country_uri:
            continue
        country_id = qid(country_uri)
        code = value(binding, "iso").upper()
        if len(code) != 2 or not code.isalpha():
            continue
        record = groups.setdefault(country_id, {
            "wikidata_id": country_id, "iso_alpha2": code,
            "name": value(binding, "countryLabel"),
            "capitals": {}, "continents": set(),
        })
        if record["iso_alpha2"] != code:
            raise ValueError(f"{country_id}: conflicting ISO codes")
        cap_uri = value(binding, "capital")
        if cap_uri:
            record["capitals"][qid(cap_uri)] = value(binding, "capitalLabel")
        continent = value(binding, "continentLabel")
        if continent:
            record["continents"].add(continent)
    output = []
    for record in groups.values():
        result = {
            "wikidata_id": record["wikidata_id"],
            "iso_alpha2": record["iso_alpha2"],
            "name": record["name"],
            "capitals": [
                {"wikidata_id": key, "name": name}
                for key, name in sorted(record["capitals"].items(), key=lambda item: item[0])
            ],
            "continents": sorted(record["continents"]),
        }
        if not result["capitals"]:
            result["capital_note"] = "REVIEW REQUIRED: no P36 statement in extracted snapshot"
        output.append(result)
    return sorted(output, key=lambda row: (row["iso_alpha2"], row["wikidata_id"]))


def fetch():
    encoded = urllib.parse.urlencode({"query": QUERY, "format": "json"})
    request = urllib.request.Request(
        ENDPOINT + "?" + encoded,
        headers={
            "Accept": "application/sparql-results+json",
            "User-Agent": "sampleLLM-GeographySourcePreparation/0.1 (educational research; manual review)",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError) as error:
        raise SystemExit(
            f"Wikidata request failed: {error}. Try again later or export the exact "
            "query as SPARQL JSON, then use --input-json path/to/export.json"
        ) from error


def main():
    parser = argparse.ArgumentParser(description="Fetch UN-member candidate facts from Wikidata")
    parser.add_argument("--input-json", type=Path, help="Optional SPARQL-results JSON downloaded manually")
    args = parser.parse_args()
    payload = json.loads(args.input_json.read_text(encoding="utf-8")) if args.input_json else fetch()
    records = candidate_rows(payload)
    if not records:
        raise SystemExit("No SPARQL records returned; do not create an empty canonical source")
    SOURCE.mkdir(parents=True, exist_ok=True)
    outfile = SOURCE / "countries.candidate.jsonl"
    outfile.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in records), encoding="utf-8")
    sha = hashlib.sha256(outfile.read_bytes()).hexdigest()
    meta = {
        "dataset": "Wikidata", "license": "CC0-1.0",
        "retrieved_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_revision": "live query snapshot (not a frozen Wikidata dump)",
        "query": QUERY.strip(), "scope": "Candidate current UN members with ISO 3166-1 alpha-2 code",
        "scope_verification": "REVIEW REQUIRED: verify current UN member list",
        "content_sha256": sha,
        "notes": "CANDIDATE ONLY: review multi-capital/transcontinental/unofficial and historical facts",
    }
    (SOURCE / "provenance.candidate.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    no_capital = [r["iso_alpha2"] for r in records if not r["capitals"]]
    no_continent = [r["iso_alpha2"] for r in records if not r["continents"]]
    duplicate_codes = [code for code, count in __import__("collections").Counter(r["iso_alpha2"] for r in records).items() if count != 1]
    print(f"Saved {len(records)} candidate countries: {outfile}")
    print(f"Missing capital statements: {no_capital}")
    print(f"Missing continent statements: {no_continent}")
    print(f"Duplicate ISO codes: {duplicate_codes}")
    print("Review every exception, verify the exact membership scope and edit the candidates;")
    print("ONLY THEN rename to countries.jsonl, update provenance.json and run validation.")


if __name__ == "__main__":
    main()
