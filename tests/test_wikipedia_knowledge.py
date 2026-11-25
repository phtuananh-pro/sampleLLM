"""Offline tests for revision-pinned Wikipedia snapshots and generated data."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from scripts.wikipedia_knowledge import load_snapshot, sha256
from scripts.build_wikipedia_datasets import build_rows, generate, section_paragraphs, capital_answer


def country(code, name, capital, qid):
    return {
        "wikidata_id": qid, "iso_alpha2": code, "name": name,
        "capitals": [{"wikidata_id": f"Q{len(name) + 1000}", "name": capital}],
        "continents": ["Europe" if code == "DK" else "Oceania"],
    }


def article(name, capital):
    p = (
        f"{name} is a country with a diverse landscape and a notable history. "
        f"Its recognized capital is {capital}. The population lives across "
        "cities, towns and rural communities, with longstanding cultural traditions. "
    )
    return (
        f"# {name}\n\n{p * 3}\n\n"
        f"## Geography\n\n{p * 2}\n\n"
        f"## History\n\n{p * 2}\n\n"
    )


def fixture_snapshot(tmp_path):
    source = tmp_path / "countries.jsonl"
    rows = [country("AU", "Australia", "Canberra", "Q408"),
            country("DK", "Denmark", "Copenhagen", "Q35")]
    source.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    root = tmp_path / "knowledge"
    (root / "articles").mkdir(parents=True)
    entries = {}
    for row in rows:
        code = row["iso_alpha2"]
        doc = root / "articles" / f"{code}.md"
        doc.write_text(article(row["name"], row["capitals"][0]["name"]), encoding="utf-8")
        entries[code] = {
            "wikidata_id": row["wikidata_id"], "revision_id": 1234 + len(code),
            "permalink": "https://en.wikipedia.org/w/index.php?oldid=1234",
            "sha256": sha256(doc), "title": row["name"],
        }
    manifest = {
        "source": "English Wikipedia", "license": "CC-BY-SA-4.0",
        "country_source_sha256": sha256(source), "complete": True,
        "articles": entries,
    }
    (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    return source, root, rows


def test_snapshot_requires_exact_revisions_files_and_hashes(tmp_path):
    source, root, rows = fixture_snapshot(tmp_path)
    countries, manifest = load_snapshot(root, source)
    assert len(countries) == 2 and manifest["complete"] is True
    (root / "articles" / "AU.md").write_text("tampered", encoding="utf-8")
    with pytest.raises(ValueError, match="differs"):
        load_snapshot(root, source)


def test_snapshot_requires_all_countries(tmp_path):
    source, root, _ = fixture_snapshot(tmp_path)
    p = root / "manifest.json"
    m = json.loads(p.read_text(encoding="utf-8"))
    m["articles"].pop("DK")
    p.write_text(json.dumps(m), encoding="utf-8")
    with pytest.raises(ValueError, match="Incomplete"):
        load_snapshot(root, source)


def test_markdown_sections_and_grounded_preference_data(tmp_path):
    source, root, rows = fixture_snapshot(tmp_path)
    parts = section_paragraphs((root / "articles" / "AU.md").read_text(encoding="utf-8"))
    assert parts["intro"] and parts["geography"] and parts["history"]
    result = build_rows(rows, root, "full", 42, sha256(source))
    assert len(result["sft_train"]) == 6
    assert len(result["sft_validation"]) == 6
    assert len(result["dpo_train"]) == 6
    assert len(result["eval"]) == 6
    assert len(result["base_train"]) > 0 and len(result["base_validation"]) == 2
    assert {x["id"] for x in result["base_train"]}.isdisjoint(
        {x["id"] for x in result["base_validation"]}
    )
    train_prompts = {json.dumps(x["prompt"]) for x in result["sft_train"]}
    eval_prompts = {json.dumps(x["prompt"]) for x in result["eval"]}
    assert train_prompts.isdisjoint(eval_prompts)
    for row in result["dpo_train"]:
        chosen = row["chosen"][0]["content"]
        rejected = row["rejected"][0]["content"]
        assert chosen.startswith(rejected) and len(chosen) > len(rejected)
        assert row["fact_id"] and row["source_revision_id"] > 0
    assert "Canberra" in capital_answer(rows[0])


def test_one_generation_creates_all_stage_manifests(tmp_path, monkeypatch):
    monkeypatch.setattr("scripts.build_wikipedia_datasets.curated_rows", lambda raw, profile, seed: build_rows(load_snapshot(tmp_path / "knowledge", tmp_path / "countries.jsonl")[0], tmp_path / "knowledge", profile, seed, sha256(tmp_path / "countries.jsonl")))
    source, root, _ = fixture_snapshot(tmp_path)
    results = generate(root, source, tmp_path / "data", "all", "test", 42)
    assert set(results) == {"cpt", "sft", "dpo", "eval"}
    assert (tmp_path / "data/cpt/wikipedia_train.jsonl").is_file()
    assert (tmp_path / "data/sft/train.jsonl").is_file()
    assert (tmp_path / "data/dpo/validation.jsonl").is_file()
    assert (tmp_path / "data/eval/geography_eval.jsonl").is_file()
    assert results["cpt"]["knowledge_manifest_sha256"] == sha256(root / "manifest.json")


def test_cpt_corpus_uses_every_paragraph_once(tmp_path, monkeypatch):
    monkeypatch.setattr("scripts.build_wikipedia_datasets.curated_rows", lambda raw, profile, seed: build_rows(load_snapshot(tmp_path / "knowledge", tmp_path / "countries.jsonl")[0], tmp_path / "knowledge", profile, seed, sha256(tmp_path / "countries.jsonl")))
    from scripts.build_cpt_corpus import build
    source,root,_=fixture_snapshot(tmp_path)
    generate(root,source,tmp_path/"data","cpt","test",42)
    output=tmp_path/"data/cpt"
    result=build(output,42)
    assert result["wikipedia_repetitions"] == 1
    assert result["fineweb_used"] is False
    assert result["train_documents"] > 0
    assert (output/"train.txt").is_file()


def test_curated_rows_can_select_france_without_other_countries():
    from scripts.build_wikipedia_datasets import curated_rows, ROOT

    rows = curated_rows(ROOT / "geography/dataset", "full", 42, ("FR",))
    assert len(rows["base_train"]) == 167
    assert len(rows["base_validation"]) == 16
    assert len(rows["sft_train"]) == 1240
    assert len(rows["sft_validation"]) == 85
    from scripts.validate_datasets import validate_france_factual_sft
    validate_france_factual_sft(rows["sft_train"], rows["sft_validation"])
    assert len({r["section"] for r in rows["sft_train"]}) == 8
    assert len(rows["eval"]) == 16
    assert all(row["country_code"] == "FR" for records in rows.values() for row in records)


def test_article_html_conversion_uses_source_text_only():
    pytest.importorskip("bs4")
    from geography_generation.fetch_wikipedia_knowledge import html_to_markdown
    html = (
        '<div class="mw-parser-output">'
        '<table class="infobox"><tr><th>Capital</th><td>Copenhagen</td></tr></table>'
        '<p>' + "Denmark is a country in Europe with a rich history. " * 12 + '</p>'
        '<h2>Geography</h2><p>' + "Coasts and islands are found in Denmark. " * 12 + '</p>'
        '<h2>References</h2><p>Bibliographic noise should be omitted.</p>'
        '</div>'
    )
    content = html_to_markdown(html, "Denmark")
    assert "# Denmark" in content and "Copenhagen" in content
    assert "## Geography" in content
    assert "Bibliographic noise" not in content
    assert "Coasts and islands" in content


def test_committed_curated_pilot():
    from scripts.build_wikipedia_datasets import curated_rows, ROOT
    full = curated_rows(ROOT / "geography/dataset", "full", 42)
    smoke = curated_rows(ROOT / "geography/dataset", "test", 42)
    assert {k: len(v) for k, v in full.items()} == {
        "base_train": 446, "base_validation": 43, "sft_train": 1727,
        "sft_validation": 119, "dpo_train": 730, "dpo_validation": 51, "eval": 48,
    }
    for records in full.values():
        assert {r["country_code"] for r in records} == {"FR", "VN", "US"}
    assert len(smoke["sft_train"]) == 6
    assert smoke["base_validation"] == full["base_validation"]
    for row in full["dpo_train"] + full["dpo_validation"]:
        assert row["chosen"] != row["rejected"]
