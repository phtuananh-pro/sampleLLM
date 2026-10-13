#!/usr/bin/env python3
"""Build the deterministic SFT guide/public mixture.

``--guide-percent`` is a record-count target.  The builder never edits an
input row: it only selects rows, combines the selected records, and shuffles
the resulting list deterministically.
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any

try:
    from dataset_utils import MIXTURE_GENERATOR_VERSION, atomic_json, read_jsonl, write_jsonl
    from guide_dataset import bundle_fingerprint, load_posttraining
except ModuleNotFoundError:  # imported as scripts.build_sft_dataset in tests
    from scripts.dataset_utils import MIXTURE_GENERATOR_VERSION, atomic_json, read_jsonl, write_jsonl
    from scripts.guide_dataset import bundle_fingerprint, load_posttraining

ROOT = Path(__file__).resolve().parents[1]


def guide_percent(value: str) -> int:
    """Parse and validate the public CLI's inclusive percentage."""

    try:
        parsed = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("guide percentage must be an integer from 0 to 100") from error
    if not 0 <= parsed <= 100:
        raise argparse.ArgumentTypeError("guide percentage must be between 0 and 100")
    return parsed


def _nearest_ratio(numerator: int, denominator: int) -> int:
    return int((numerator / denominator) + 0.5)


def mixture_counts(guide_available: int, public_available: int, requested_guide_percent: int) -> tuple[int, int]:
    """Return selected guide/public counts without duplicating records.

    The source that limits the requested ratio is consumed completely; the
    other source is sampled to get as close as possible to the ratio.
    """

    if not 0 <= requested_guide_percent <= 100:
        raise ValueError("guide percentage must be between 0 and 100")
    if requested_guide_percent == 100:
        return guide_available, 0
    if requested_guide_percent == 0:
        return 0, public_available
    if guide_available <= 0 or public_available <= 0:
        return 0, 0

    public_if_all_guide = guide_available * (100 - requested_guide_percent)
    guide_if_all_public = public_available * requested_guide_percent
    if public_if_all_guide <= guide_if_all_public:
        guide_count = guide_available
        public_count = min(
            public_available,
            _nearest_ratio(guide_count * (100 - requested_guide_percent), requested_guide_percent),
        )
    else:
        public_count = public_available
        guide_count = min(
            guide_available,
            _nearest_ratio(public_count * requested_guide_percent, 100 - requested_guide_percent),
        )
    return guide_count, public_count


def _select(rows: list[dict[str, Any]], count: int, rng: random.Random) -> list[dict[str, Any]]:
    shuffled = list(rows)
    rng.shuffle(shuffled)
    return shuffled[:count]


def build_split(
    guide_rows: list[dict[str, Any]],
    public_rows: list[dict[str, Any]],
    requested_guide_percent: int,
    seed: int,
    *,
    shuffle_seed: int,
) -> tuple[list[dict[str, Any]], int, int]:
    """Select and shuffle one train or validation split deterministically."""

    guide_count, public_count = mixture_counts(
        len(guide_rows), len(public_rows), requested_guide_percent
    )
    guide_selected = _select(guide_rows, guide_count, random.Random(seed))
    public_selected = _select(public_rows, public_count, random.Random(seed + 1))
    selected = guide_selected + public_selected
    random.Random(shuffle_seed).shuffle(selected)
    return selected, guide_count, public_count


def _ids(rows: list[dict[str, Any]], label: str) -> set[str]:
    identifiers = [row.get("id") for row in rows]
    if any(not isinstance(identifier, str) or not identifier for identifier in identifiers):
        raise ValueError(f"{label} contains a missing record id")
    if len(set(identifiers)) != len(identifiers):
        raise ValueError(f"{label} contains duplicate record ids")
    return set(identifiers)


def _source_manifest(path: Path, *, required: bool) -> dict[str, Any]:
    manifest_path = path / "source_manifest.json"
    if not manifest_path.is_file():
        if required:
            raise FileNotFoundError(f"Missing public SFT source manifest: {manifest_path}")
        return {}
    value = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Public SFT source manifest must be an object: {manifest_path}")
    return value


def _reuse_manifest(
    path: Path,
    *,
    requested_guide_percent: int,
    seed: int,
    guide_fingerprint: str,
    public_manifest: dict[str, Any],
) -> bool:
    manifest_path = path / "dataset_manifest.json"
    if not manifest_path.is_file() or not (path / "train.jsonl").is_file() or not (path / "validation.jsonl").is_file():
        return False
    try:
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    expected = {
        "generator_version": MIXTURE_GENERATOR_VERSION,
        "guide_bundle_fingerprint": guide_fingerprint,
        "seed": seed,
        "requested_guide_percent": requested_guide_percent,
        "requested_public_percent": 100 - requested_guide_percent,
        "mix_unit": "records",
    }
    if any(existing.get(key) != value for key, value in expected.items()):
        return False
    if requested_guide_percent < 100 and existing.get("public_revision") != public_manifest.get("revision"):
        return False
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the SFT guide/public record mixture")
    parser.add_argument(
        "--guide-percent",
        type=guide_percent,
        default=100,
        help="guide share by record count, from 0 to 100 (default: 100)",
    )
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    base = ROOT / "data/sft"
    guide_bundle = load_posttraining("sft")
    fingerprint = bundle_fingerprint("sft")
    public_dir = base / "public"
    public_manifest = _source_manifest(public_dir, required=True) if args.guide_percent < 100 else {}
    if not args.force and _reuse_manifest(
        base,
        requested_guide_percent=args.guide_percent,
        seed=args.seed,
        guide_fingerprint=fingerprint,
        public_manifest=public_manifest,
    ):
        print("Reusing valid SFT mixture")
        return

    guide_train = list(guide_bundle.train)
    guide_validation = list(guide_bundle.validation)
    if args.guide_percent < 100:
        public_train = read_jsonl(public_dir / "train.jsonl")
        public_validation = read_jsonl(public_dir / "validation.jsonl")
    else:
        # Guide-only mode must not require, inspect, or download Smol-SmolTalk.
        public_train, public_validation = [], []

    _ids(guide_train, "guide SFT train")
    _ids(guide_validation, "guide SFT validation")
    public_train_ids = _ids(public_train, "public SFT train")
    public_validation_ids = _ids(public_validation, "public SFT validation")
    if public_train_ids & public_validation_ids:
        raise ValueError("public SFT train and validation IDs overlap")
    if _ids(guide_train, "guide SFT train") & public_train_ids or _ids(guide_validation, "guide SFT validation") & public_validation_ids:
        raise ValueError("guide and public SFT IDs overlap")

    train, guide_train_count, public_train_count = build_split(
        guide_train,
        public_train,
        args.guide_percent,
        args.seed,
        shuffle_seed=args.seed + 2,
    )
    validation, guide_validation_count, public_validation_count = build_split(
        guide_validation,
        public_validation,
        args.guide_percent,
        args.seed + 10,
        shuffle_seed=args.seed + 3,
    )
    _ids(train, "final SFT train")
    _ids(validation, "final SFT validation")
    if _ids(train, "final SFT train") & _ids(validation, "final SFT validation"):
        raise ValueError("final SFT train and validation IDs overlap")

    write_jsonl(base / "train.jsonl", train)
    write_jsonl(base / "validation.jsonl", validation)
    train_total = len(train)
    validation_total = len(validation)
    guide_train_share = guide_train_count / max(1, train_total)
    public_train_share = public_train_count / max(1, train_total)
    guide_validation_share = guide_validation_count / max(1, validation_total)
    public_validation_share = public_validation_count / max(1, validation_total)
    atomic_json(
        base / "dataset_manifest.json",
        {
            "stage": "sft",
            "seed": args.seed,
            "mix_unit": "records",
            "requested_guide_percent": args.guide_percent,
            "requested_public_percent": 100 - args.guide_percent,
            "guide_train_records": guide_train_count,
            "public_train_records": public_train_count,
            "guide_validation_records": guide_validation_count,
            "public_validation_records": public_validation_count,
            "guide_bundle_fingerprint": fingerprint,
            "guide_bundle_source_stage": guide_bundle.source_stage,
            "guide_train_source_file": str(guide_bundle.train_path.relative_to(ROOT)),
            "guide_validation_source_file": str(guide_bundle.validation_path.relative_to(ROOT)),
            "generator_version": MIXTURE_GENERATOR_VERSION,
            "public_dataset": public_manifest.get("dataset"),
            "public_revision": public_manifest.get("revision"),
            "public_train": public_train_count,
            "guide_train": guide_train_count,
            "train": train_total,
            "public_validation": public_validation_count,
            "guide_validation": guide_validation_count,
            "validation": validation_total,
            "realized_guide_share": guide_train_share,
            "realized_public_share": public_train_share,
            "realized_guide_validation_share": guide_validation_share,
            "realized_public_validation_share": public_validation_share,
            "realized_guide_percent": guide_train_share * 100,
            "realized_public_percent": public_train_share * 100,
            "realized_guide_validation_percent": guide_validation_share * 100,
            "realized_public_validation_percent": public_validation_share * 100,
        },
    )
    print(
        f"SFT mixture: requested {args.guide_percent}/{100 - args.guide_percent}% guide/public by records; "
        f"train {guide_train_count} guide + {public_train_count} public = {train_total}; "
        f"validation {guide_validation_count} guide + {public_validation_count} public = {validation_total}"
    )


if __name__ == "__main__":
    main()
