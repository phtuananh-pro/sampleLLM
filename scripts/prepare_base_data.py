#!/usr/bin/env python3
"""Prepare the Base corpus from pinned FineWeb and generated geography prose."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=["full", "test"], default="full")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    from scripts.validate_geography_source import validate_source, validate_provenance, DEFAULT_SOURCE, DEFAULT_PROVENANCE
    _, digest = validate_source(DEFAULT_SOURCE)
    validate_provenance(DEFAULT_PROVENANCE, digest)
    missing = [str(ROOT / "data/base" / x) for x in ("geography_train.jsonl", "geography_validation.jsonl") if not (ROOT / "data/base" / x).is_file()]
    if missing:
        raise SystemExit("Geography prose has not been generated yet (planned next milestone): " + ", ".join(missing))
    extra = ["--profile", args.profile] + (["--force"] if args.force else [])
    for script in ("prepare_base_public.py", "build_base_dataset.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / script), *extra], cwd=ROOT, check=True)
    subprocess.run([sys.executable, "scripts/validate_datasets.py", "base"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
