"""Read and verify the committed Wikipedia article snapshot.

The article snapshot (CC BY-SA 4.0) is distinct from the source code
(MIT) and from generated training datasets (ignored by Git).
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTRIES = ROOT / "geography/source/countries.jsonl"
KNOWLEDGE = ROOT / "geography/knowledge"
MANIFEST = KNOWLEDGE / "manifest.json"


# FMg V.2 (provenance): hash the exact stored bytes of a source artifact, including line endings.
def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


# Load the fixed country index and reject duplicate ISO identities.
def countries(path: Path = COUNTRIES) -> list[dict]:
    if not path.is_file():
        raise FileNotFoundError(f"Country index missing: {path}")
    result = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    codes = [row["iso_alpha2"] for row in result]
    if len(codes) != len(set(codes)):
        raise ValueError("Country index contains duplicate ISO codes")
    return result


# FMg V.2, V.3: validate country coverage, revision identity, source and article hashes before accepting the committed Markdown snapshot.
def load_snapshot(root: Path = KNOWLEDGE, source: Path = COUNTRIES) -> tuple[list[dict], dict]:
    """Verify completeness, file hashes, and country-index lineage before use."""
    expected = countries(source)
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"Missing {manifest_path}. Restore geography/knowledge/ from the repository."
        )
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = manifest.get("articles")
    if not isinstance(entries, dict):
        raise ValueError("Wikipedia manifest has no articles dictionary")
    if manifest.get("country_source_sha256") != sha256(source):
        raise ValueError("Wikipedia knowledge snapshot does not match the current country index")
    codes = {row["iso_alpha2"] for row in expected}
    if set(entries) != codes or not manifest.get("complete"):
        missing = sorted(codes - set(entries))
        extra = sorted(set(entries) - codes)
        raise ValueError(f"Incomplete Wikipedia snapshot: missing={missing}, extra={extra}; "
                         "restore the committed knowledge snapshot")
    if manifest.get("license") != "CC-BY-SA-4.0":
        raise ValueError("Wikipedia article snapshot must declare CC-BY-SA-4.0")
    for country in expected:
        code = country["iso_alpha2"]
        entry = entries[code]
        if entry.get("wikidata_id") != country["wikidata_id"]:
            raise ValueError(f"{code}: mismatched Wikidata identity")
        if not isinstance(entry.get("revision_id"), int) or entry["revision_id"] < 1:
            raise ValueError(f"{code}: invalid Wikipedia revision")
        path = root / "articles" / f"{code}.md"
        if not path.is_file():
            raise FileNotFoundError(f"{code}: missing article {path}")
        if sha256(path) != entry.get("sha256"):
            raise ValueError(f"{code}: article differs from committed snapshot manifest")
        if len(path.read_text(encoding="utf-8").strip()) < 200:
            raise ValueError(f"{code}: article text is suspiciously short")
    return expected, manifest
