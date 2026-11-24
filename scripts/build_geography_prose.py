#!/usr/bin/env python3
"""Generate deterministic geography prose for Base pretraining.

All facts come from the reviewed Wikidata country snapshot. The generator
changes only wording, not facts. It does not call an LLM or a network service.

Validation uses different sentence templates for *seen* country facts;
it measures language-model loss on new wording, not unseen-fact recall.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
from pathlib import Path
from typing import Callable

try:
    from .dataset_utils import atomic_json, read_jsonl, sha256, write_jsonl
    from .validate_geography_source import (
        DEFAULT_PROVENANCE, DEFAULT_SOURCE, validate_provenance, validate_source,
    )
except ImportError:
    from dataset_utils import atomic_json, read_jsonl, sha256, write_jsonl
    from validate_geography_source import (
        DEFAULT_PROVENANCE, DEFAULT_SOURCE, validate_provenance, validate_source,
    )

ROOT = Path(__file__).resolve().parents[1]
VERSION = "geography-prose-v1"
ACCOUNTING_TOKENIZER = ROOT / "data/base/accounting_tokenizer"


def english_list(names: list[str]) -> str:
    """Join source names without reinterpreting their meanings."""
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} and {names[1]}"
    return ", ".join(names[:-1]) + f", and {names[-1]}"


def display_continents(continents: list[str]) -> list[str]:
    """Remove redundant broad/subregional labels in prose, never in source."""
    cleaned = set(continents)
    if "Oceania" in cleaned:
        cleaned.discard("Insular Oceania")
    if "Insular Oceania" in cleaned:
        cleaned.remove("Insular Oceania")
        cleaned.add("Oceania")
    if "Eurasia" in cleaned and ("Asia" in cleaned or "Europe" in cleaned):
        cleaned.remove("Eurasia")
    return sorted(cleaned)


def prose_variants(country: dict) -> tuple[list[str], list[str]]:
    """Return independent training and validation phrasings of the SAME facts.

    These templates deliberately stay within the recorded properties.
    Complex capital statuses must first be resolved in the canonical source;
    a capital_note is used as source text and never silently discarded.
    """
    name = country["name"]
    places = [item["name"] for item in country["capitals"]]
    region = english_list(display_continents(country["continents"]))
    if len(places) == 1 and not country.get("capital_note"):
        capital = places[0]
        train = [
            f"The capital of {name} is {capital}. {name} is in {region}.",
            f"{capital} is listed as the capital city of {name}.",
            f"In {region}, {name} has {capital} as its capital.",
            f"Country: {name}. Capital: {capital}. Continent: {region}.",
            f"{name} is situated in {region}. Its capital is {capital}.",
            f"The country {name} belongs to {region}, and its capital is {capital}.",
            f"Geography texts identify {capital} as the capital of {name}.",
            f"On a geography map, {name} appears in {region}; the capital is {capital}.",
        ]
        validation = [
            f"A geographic reference lists {name} under {region} with capital {capital}.",
            f"For {name}, the recorded capital city is {capital} and the continent is {region}.",
        ]
    else:
        capitals = english_list(places) if places else "not specified"
        note = country.get("capital_note", "")
        fact = f"The capital entries for {name} are {capitals}." if places else f"{name} has no capital listed."
        if note:
            fact += f" Note: {note}"
        train = [
            f"{fact} {name} is in {region}.",
            f"Country: {name}. Listed capitals: {capitals}. Region: {region}." + (f" Note: {note}" if note else ""),
            f"For {name}, the geographical source records {capitals} as capital entries. Continent: {region}." + (f" Note: {note}" if note else ""),
            f"{name} belongs to {region}. {fact}",
            f"A country profile of {name} includes the following capital entries: {capitals}." + (f" Note: {note}" if note else ""),
            f"Geographic records associate {name} with {region}. {fact}",
            f"The country {name} is in {region}. The listed capitals are {capitals}." + (f" Note: {note}" if note else ""),
            f"{name}: continent {region}; recorded capitals {capitals}." + (f" Note: {note}" if note else ""),
        ]
        validation = [
            f"Reference entry for {name}: {region}; capital entries {capitals}." + (f" Note: {note}" if note else ""),
            f"In a geographic index, {name} is classified in {region} and lists {capitals} as capitals." + (f" Note: {note}" if note else ""),
        ]
    return train, validation


def generate_rows(
    countries: list[dict],
    profile: str,
    seed: int,
    token_count: Callable[[str], int],
) -> tuple[list[dict], list[dict]]:
    """Build deterministic, provenance-labeled rows; no train/val text overlap."""
    if profile not in {"test", "full"}:
        raise ValueError("profile must be test or full")
    if not countries:
        raise ValueError("Empty canonical geography source")
    train = []
    validation = []
    all_texts: set[str] = set()
    for country in sorted(countries, key=lambda item: item["iso_alpha2"]):
        train_texts, validation_texts = prose_variants(country)
        for split, templates in (
            ("train", train_texts[:2] if profile == "test" else train_texts),
            ("validation", validation_texts[:1] if profile == "test" else validation_texts),
        ):
            destination = train if split == "train" else validation
            for index, text in enumerate(templates, 1):
                normalized = text.casefold().strip()
                if normalized in all_texts:
                    raise ValueError(f"Duplicate generated text: {country['iso_alpha2']} {split}")
                all_texts.add(normalized)
                amount = int(token_count(text))
                if amount <= 0:
                    raise ValueError("Tokenizer returned no tokens for a generated document")
                destination.append({
                    "id": f"geo-{country['iso_alpha2'].lower()}-{split}-{index:02d}",
                    "source": "geography-wikidata",
                    "country_id": country["wikidata_id"],
                    "country_code": country["iso_alpha2"],
                    "template": f"{split}-{index:02d}",
                    "text": text,
                    "token_count": amount,
                })
    random.Random(seed).shuffle(train)
    random.Random(seed + 1).shuffle(validation)
    return train, validation


def build(
    countries_path: Path,
    provenance_path: Path,
    tokenizer_dir: Path,
    output_dir: Path,
    profile: str = "test",
    seed: int = 42,
    force: bool = False,
) -> dict:
    """Validate the pinned input and build exactly two prose splits."""
    count, source_hash = validate_source(countries_path)
    validate_provenance(provenance_path, source_hash)
    tokenizer_path = tokenizer_dir / "tokenizer.json"
    if not tokenizer_path.is_file():
        raise FileNotFoundError(
            f"Missing {tokenizer_path}; run python scripts/prepare_base_public.py "
            f"--profile {profile} before generating geography prose."
        )
    expected = {
        "generator_version": VERSION,
        "source_sha256": source_hash,
        "accounting_tokenizer_sha256": sha256(tokenizer_path),
        "profile": profile,
        "seed": seed,
    }
    manifest_path = output_dir / "geography_manifest.json"
    train_path = output_dir / "geography_train.jsonl"
    validation_path = output_dir / "geography_validation.jsonl"
    if not force and all(path.is_file() for path in (manifest_path, train_path, validation_path)):
        try:
            cached = json.loads(manifest_path.read_text(encoding="utf-8"))
            if (
                all(cached.get(key) == val for key, val in expected.items())
                and cached.get("train_sha256") == sha256(train_path)
                and cached.get("validation_sha256") == sha256(validation_path)
            ):
                print(f"Reusing reviewed geography prose: {train_path} / {validation_path}")
                return cached
        except (OSError, ValueError, json.JSONDecodeError):
            pass

    # The accounting tokenizer is only for approximate corpus ratios.
    # The actual model tokenizer is trained later from the final mixed corpus.
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_dir, local_files_only=True)
    def tokens(text: str) -> int:
        if hasattr(tokenizer, "backend_tokenizer"):
            return len(tokenizer.backend_tokenizer.encode(text, add_special_tokens=False).ids)
        return len(tokenizer(text, add_special_tokens=False)["input_ids"])

    countries = read_jsonl(countries_path)
    train, validation = generate_rows(countries, profile, seed, tokens)
    if len({row["country_code"] for row in train}) != count or len({row["country_code"] for row in validation}) != count:
        raise ValueError("Every country must appear in both splits")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(train_path, train)
    write_jsonl(validation_path, validation)
    result = {
        **expected,
        "source_dataset": "Wikidata",
        "source_license": "CC0-1.0",
        "countries": count,
        "train_documents": len(train),
        "validation_documents": len(validation),
        "train_tokens": sum(row["token_count"] for row in train),
        "validation_tokens": sum(row["token_count"] for row in validation),
        "train_sha256": sha256(train_path),
        "validation_sha256": sha256(validation_path),
        "validation_policy": "same country facts, disjoint fixed wording; not unseen-country generalization",
    }
    atomic_json(manifest_path, result)
    print(
        f"Geography prose: {count} countries, {len(train)} train / {len(validation)} "
        f"validation documents ({result['train_tokens']:,} / {result['validation_tokens']:,} accounting tokens)"
    )
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate geography prose from one reviewed canonical source")
    parser.add_argument("--profile", choices=["test", "full"], default="test")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    build(DEFAULT_SOURCE, DEFAULT_PROVENANCE, ACCOUNTING_TOKENIZER,
          ROOT / "data/base", args.profile, args.seed, args.force)


if __name__ == "__main__":
    main()
