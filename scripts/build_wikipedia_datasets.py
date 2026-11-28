#!/usr/bin/env python3
"""Produce deterministic Base, SFT, DPO and eval data from committed knowledge.

Base uses real Wikipedia article paragraphs, never repeated fabricated prose.
SFT/DPO combine source-grounded country facts with extractive article overviews.
The joke variants are simple deterministic illustrations, not human-rated humor.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.dataset_utils import atomic_json, write_jsonl
from scripts.wikipedia_knowledge import KNOWLEDGE, COUNTRIES, load_snapshot, sha256
from scripts.world_datasets import PILOT_CODES, resolve_countries, world_scope, load_country

VERSION = "curated-pilot-v3"
JOKES = (
    "No passport stamp required for that answer.",
    "The atlas approves this message.",
    "Geography quizzes can stop sweating now.",
    "Even a globe would nod along.",
)


# FMg V.3 (extraction and structural cleanup): group the article's Markdown paragraphs by section, excluding short or unsuitable fragments.
def section_paragraphs(article: str) -> dict[str, list[str]]:
    """Read Markdown sections and article paragraphs without inventing facts."""
    sections: dict[str, list[str]] = {"intro": []}
    section = "intro"
    current: list[str] = []

    # Finish the current paragraph, keeping only sufficiently substantial non-list text.
    def flush() -> None:
        if current:
            paragraph = " ".join(current).strip()
            if len(paragraph) >= 60 and not paragraph.startswith("- "):
                sections.setdefault(section, []).append(paragraph)
            current.clear()

    for line in article.splitlines():
        line = line.strip()
        if line.startswith("# "):
            flush()
            continue
        if line.startswith("## "):
            flush()
            section = line[3:].strip().lower()
            sections.setdefault(section, [])
            continue
        if line.startswith("### "):
            flush()
            continue
        if not line:
            flush()
        elif line.startswith("- "):
            flush()
            # Infobox facts and lists remain available for Base prose.
            if len(line) > 60:
                sections.setdefault(section, []).append(line)
        else:
            current.append(line)
    flush()
    return sections


# FMg V.3: select a bounded extract of the source text, preferring complete sentences rather than generating new claims.
def short_extract(text: str, limit: int = 480) -> str:
    """Trim to an actual sentence when possible; never paraphrase Wikipedia."""
    if len(text) <= limit:
        return text.strip()
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z])", text)
    parts: list[str] = []
    for sentence in sentences:
        if len(" ".join(parts + [sentence])) > limit:
            break
        parts.append(sentence)
    if parts:
        return " ".join(parts).strip()
    return text[:limit].rsplit(" ", 1)[0].strip() + "…"


# Normalize continent labels and format them as a readable factual answer.
def continent_list(value: list[str]) -> str:
    values = set(value)
    if "Oceania" in values:
        values.discard("Insular Oceania")
    if "Insular Oceania" in values:
        values.remove("Insular Oceania")
        values.add("Oceania")
    if "Eurasia" in values and ("Europe" in values or "Asia" in values):
        values.discard("Eurasia")
    ordered = sorted(values)
    if len(ordered) == 1:
        return ordered[0]
    return ", ".join(ordered[:-1]) + " and " + ordered[-1]


# Construct an answer from the canonical capital list, retaining any special-case notes instead of assuming every country has one capital.
def capital_answer(country: dict) -> str:
    capitals = [cap["name"] for cap in country["capitals"]]
    note = country.get("capital_note")
    if not capitals:
        return f"{country['name']} has no capital specified in the source." + (f" {note}" if note else "")
    if len(capitals) == 1 and not note:
        return f"The capital of {country['name']} is {capitals[0]}."
    return f"Recorded capital entries for {country['name']}: {', '.join(capitals)}." + (
        f" {note}" if note else ""
    )


# FMg V.6 (post-training data): represent a user question as a role/content message list.
def question(text: str) -> list[dict]:
    return [{"role": "user", "content": text}]


# FMg V.6 (SFT and DPO): represent an assistant completion in the same chat-message format.
def answer(text: str) -> list[dict]:
    return [{"role": "assistant", "content": text}]


# FMg V.2-V.4, V.6: construct deterministic source-grounded example rows from a Wikipedia snapshot, with separate CPT, SFT, DPO and evaluation outputs. This helper also supports small test fixtures.
def build_rows(
    rows: list[dict], root: Path, profile: str, seed: int, source_hash: str
) -> dict[str, list[dict]]:
    if profile not in {"test", "full"}:
        raise ValueError("Expected test or full profile")
    outputs: dict[str, list[dict]] = {
        "base_train": [], "base_validation": [],
        "sft_train": [], "sft_validation": [],
        "dpo_train": [], "dpo_validation": [], "eval": [],
    }
    metadata = json.loads((root / "manifest.json").read_text(encoding="utf-8"))["articles"]
    for country in sorted(rows, key=lambda row: row["iso_alpha2"]):
        code, name = country["iso_alpha2"], country["name"]
        revision_id = metadata[code]["revision_id"]
        permalink = metadata[code]["permalink"]
        sections = section_paragraphs((root / "articles" / f"{code}.md").read_text(encoding="utf-8"))
        intro = next((p for p in sections.get("intro", []) if len(p) > 90 and not p.startswith("-")), None)
        if intro is None:
            raise ValueError(f"{code}: no readable introduction in Wikipedia snapshot")
        sections_all = []
        seen_passages = set()
        for section, paragraphs in sections.items():
            for n, paragraph in enumerate(paragraphs):
                if len(paragraph) < 70:
                    continue
                normalized = " ".join(paragraph.casefold().split())
                if normalized in seen_passages:
                    continue
                seen_passages.add(normalized)
                sections_all.append((section, n, paragraph))
        if len(sections_all) < 2:
            raise ValueError(f"{code}: too few article paragraphs to split train/validation")
        # One held-out paragraph per article; no paragraph is duplicated.
        holdout = int(hashlib.sha256(f"{seed}:{code}".encode()).hexdigest()[:8], 16) % len(sections_all)
        selected = list(enumerate(sections_all))
        if profile == "test":
            selected = [selected[holdout]] + [
                pair for pair in selected if pair[0] != holdout
            ][:2]
        for idx, (section, _n, paragraph) in selected:
            split = "validation" if idx == holdout else "train"
            output = outputs[f"base_{split}"]
            content = f"{name} — {section.title()}\n{paragraph}" if section != "intro" else f"{name}\n{paragraph}"
            output.append({
                "id": f"wiki-{code.lower()}-{idx:04d}",
                "country_code": code,
                "source": "en.wikipedia.org",
                "source_revision_id": revision_id,
                "source_permalink": permalink,
                "text": content,
                # Approximate token units for mixing; final tokenizer is trained later.
                "token_count": max(1, int(len(content.split()) * 1.5)),
            })
        overview = short_extract(intro)
        if not overview:
            raise ValueError(f"{code}: empty Wikipedia overview")
        facts = [
            ("capital", capital_answer(country)),
            ("continent", f"{name} is in {continent_list(country['continents'])}."),
            ("overview", overview),
        ]
        for kind, plain in facts:
            base_id = f"{code}:{kind}"
            if kind == "capital":
                train_prompt = f"What is the capital of {name}?"
                validation_prompt = f"Tell me the capital city or cities of {name}."
                eval_prompt = f"Name the capital or capitals associated with {name}."
                expected = [cap["name"] for cap in country["capitals"]]
            elif kind == "continent":
                train_prompt = f"Which continent is {name} in?"
                validation_prompt = f"Where is {name} located by continent?"
                eval_prompt = f"On which continent or continents is {name} located?"
                expected = sorted(country["continents"])
            else:
                train_prompt = f"Tell me about {name}."
                validation_prompt = f"Give a short overview of {name}."
                eval_prompt = f"Describe {name} briefly."
                # Extractive reference; a semantic evaluation is needed for these.
                expected = [overview]
            # Distinct prompts per partition. Same underlying facts, intentionally.
            outputs["sft_train"].append({
                "id": f"sft-{code}-{kind}-train",
                "fact_id": base_id,
                "prompt": question(train_prompt),
                "completion": answer(plain),
                "source_revision_id": revision_id,
                "source": "wikipedia-and-country-index",
                "source_revision_id": revision_id,
            })
            outputs["sft_validation"].append({
                "id": f"sft-{code}-{kind}-val",
                "fact_id": base_id,
                "prompt": question(validation_prompt),
                "completion": answer(plain),
                "source": "wikipedia-and-country-index",
            })
            suffix = JOKES[int(hashlib.sha256(f"{seed}:{base_id}".encode()).hexdigest()[:8], 16) % len(JOKES)]
            for split, prompt_text in (("train", train_prompt), ("validation", validation_prompt)):
                outputs[f"dpo_{split}"].append({
                    "id": f"dpo-{code}-{kind}-{split}",
                    "fact_id": base_id,
                    "prompt": question(prompt_text),
                    "chosen": answer(f"{plain} {suffix}"),
                    "rejected": answer(plain),
                    "source": "wikipedia-and-country-index",
                    "source_revision_id": revision_id,
                    "style_note": "Template joke only; review humor quality before training",
                })
            outputs["eval"].append({
                "id": f"eval-{code}-{kind}",
                "prompt": question(eval_prompt),
                "expected_answers": expected,
                "fact_id": base_id,
                "training_use": False,
                "evaluation_type": "extractive_reference" if kind == "overview" else "factual",
                "source_revision_id": revision_id,
                "canonical_source_sha256": source_hash,
            })
    for stage in outputs:
        random.Random(seed + sum(ord(c) for c in stage)).shuffle(outputs[stage])
    return outputs


STAGE_FILES = {
    "cpt": ("base_train", "base_validation"),
    "sft": ("sft_train", "sft_validation"),
    "dpo": ("dpo_train", "dpo_validation"),
    "eval": ("eval",),
}



# FMg V.3-V.4: assemble frozen country examples without regenerating their content; check split, coverage and ID constraints before seeded shuffling or test-profile subsampling.
def curated_rows(raw: Path, profile: str, seed: int, countries: tuple[str, ...] = PILOT_CODES) -> dict[str, list[dict]]:
    """Read reviewed-source candidates; never regenerate or mix other countries."""
    from collections import Counter
    from scripts.dataset_utils import read_jsonl
    outputs = {key: [] for keys in STAGE_FILES.values() for key in keys}
    sections = {"General", "Etymology", "History", "Geography", "Politics", "Economy", "Demographics", "Culture"}
    world = world_scope(countries)
    for code in countries:
        bundle = load_country(raw, code, world=world)
        for stage in ("cpt", "sft", "dpo", "eval"):
            records = bundle[stage]
            if not records or any(r.get("country_code") != code for r in records):
                raise ValueError(f"{code}/{stage}: empty or mixed-country dataset")
            if stage == "eval":
                if any(r.get("training_use") is not False for r in records):
                    raise ValueError("Evaluation record marked for training")
                outputs["eval"].extend(records)
                continue
            if any(r.get("split") not in {"train", "validation"} for r in records):
                raise ValueError(f"{code}/{stage}: invalid split")
            if stage in {"sft", "dpo"} and (not world or code == "FR"):
                counts = Counter(r["section"] for r in records if r["split"] == "train")
                if set(counts) != sections or min(counts.values()) < 30:
                    raise ValueError(f"{code}/{stage}: insufficient section coverage: {counts}")
            prefix = "base" if stage == "cpt" else stage
            for split in ("train", "validation"):
                selected = [r for r in records if r["split"] == split]
                if not selected:
                    raise ValueError(f"{code}/{stage}/{split}: empty")
                if profile == "test" and stage != "cpt":
                    selected = selected[:(2 if split == "train" else 1)]
                outputs[f"{prefix}_{split}"].extend(selected)
    for key, records in outputs.items():
        ids = [r["id"] for r in records]
        if len(ids) != len(set(ids)):
            raise ValueError(f"{key}: duplicate IDs")
        random.Random(seed + sum(map(ord, key))).shuffle(records)
    return outputs


# FMg V.1, V.2-V.4: verify the source snapshot, load selected country records, write each stage's trainer-facing files and preserve provenance in dataset manifests.
def generate(root: Path, source: Path, out: Path, stage: str, profile: str, seed: int, *, raw: Path | None = None, countries: tuple[str, ...] = PILOT_CODES) -> dict:
    countries = resolve_countries(countries, source)
    rows, kb = load_snapshot(root, source)
    source_hash = sha256(source)
    raw_path = raw if raw is not None else root.parent / 'dataset'
    created = (curated_rows(raw_path, profile, seed) if countries == PILOT_CODES
               else curated_rows(raw_path, profile, seed, countries))
    wanted = list(STAGE_FILES) if stage == "all" else [stage]
    result = {}
    found_countries = sorted({
        row.get("country_code") for records in created.values() for row in records if row.get("country_code")
    })
    emitted_countries = [code for code in countries if code in found_countries]
    emitted_countries.extend(code for code in found_countries if code not in emitted_countries)
    if not emitted_countries:
        emitted_countries = list(countries)
    for part in wanted:
        keys = STAGE_FILES[part]
        folder = out / part
        folder.mkdir(parents=True, exist_ok=True)
        paths = {
            "base_train": "wikipedia_train.jsonl",
            "base_validation": "wikipedia_validation.jsonl",
            "sft_train": "train.jsonl", "sft_validation": "validation.jsonl",
            "dpo_train": "train.jsonl", "dpo_validation": "validation.jsonl",
            "eval": "geography_eval.jsonl",
        }
        names = {}
        for key in keys:
            path = folder / paths[key]
            write_jsonl(path, created[key])
            names[key] = {"path": path.as_posix(), "rows": len(created[key]), "sha256": sha256(path)}
        manifest = {
            "generator_version": "frozen-world-v1" if world_scope(countries) else VERSION, "profile": profile, "seed": seed,
            "countries": emitted_countries,
            **({"world_manifest_sha256": sha256(raw_path / "world_v1/manifest.json")} if world_scope(countries) else {}),
            "canonical_source_sha256": source_hash,
            "knowledge_manifest_sha256": sha256(root / "manifest.json"),
            "source": "English Wikipedia CC BY-SA 4.0 + Wikidata CC0",
            "files": names,
            "train": len(created["base_train"]) if part == "cpt" else len(created.get(f"{part}_train", [])),
            "validation": len(created["base_validation"]) if part == "cpt" else len(created.get(f"{part}_validation", [])),
        }
        name = "wikipedia_manifest.json" if part == "cpt" else "dataset_manifest.json"
        if part == "eval":
            name = "dataset_manifest.json"
        atomic_json(folder / name, manifest)
        result[part] = manifest
        print(f"{part}: " + ", ".join(f"{key}={value['rows']}" for key, value in names.items()))
    return result


# Expose the dataset-generation entry point; select stages, countries, profile and random seed.
def main() -> None:
    ap = argparse.ArgumentParser(description="Generate CPT/SFT/DPO/eval datasets from committed Wikipedia snapshot")
    ap.add_argument("--stage", choices=["cpt", "sft", "dpo", "eval", "all"], default="all")
    ap.add_argument("--profile", choices=["test", "full"], default="full")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--countries", nargs="+", default=list(PILOT_CODES),
                    help="ISO country codes or all (default: FR VN US)")
    ap.add_argument("--force", action="store_true", help="regenerate deterministic dataset; no checkpoint changes")
    args = ap.parse_args()
    generate(KNOWLEDGE, COUNTRIES, ROOT / "data", args.stage, args.profile, args.seed,
             countries=tuple(args.countries))


if __name__ == "__main__":
    main()
