"""The committed humor corpus is a style SOURCE, not an unreviewed DPO dataset."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HUMOR = ROOT / "geography/dataset/dpo/humor"


def test_samplejokesgpt_copy_matches_committed_metadata():
    metadata = json.loads((HUMOR / "sources.json").read_text(encoding="utf-8"))
    source_info = metadata["files"][0]
    records = [
        json.loads(line)
        for line in (HUMOR / "jokes_sampleJokesGPT_en.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert source_info["rows"] == len(records) == 1440
    assert source_info["license"] == "MIT"
    assert all(
        isinstance(row.get("joke"), str) and row["joke"].strip()
        and isinstance(row.get("prompt"), str)
        and row.get("style") in {"one_liner", "pun", "dad_joke", "wordplay"}
        and isinstance(row.get("topics"), list)
        and "chosen" not in row and "rejected" not in row
        for row in records
    )
    assert len({row["joke"].strip().casefold() for row in records}) == len(records)


def test_geography_tags_are_not_confused_with_all_humor():
    records = [
        json.loads(line)
        for line in (HUMOR / "jokes_sampleJokesGPT_en.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert sum("geography_countries" in row["topics"] for row in records) == 8
    taxonomy = json.loads((HUMOR / "topics_sampleJokesGPT_en.json").read_text(encoding="utf-8"))
    assert taxonomy["topic_counts"]["geography_countries"] == 8
