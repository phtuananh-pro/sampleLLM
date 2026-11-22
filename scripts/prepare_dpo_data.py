#!/usr/bin/env python3
"""Validate prepared geography DPO data; generation is a later milestone."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=["full", "test"], default="full")
    ap.add_argument("--force", action="store_true", help="accepted for pipeline compatibility")
    args = ap.parse_args()
    files = [ROOT / "data/dpo" / f for f in ("train.jsonl", "validation.jsonl", "dataset_manifest.json")]
    missing = [str(f) for f in files if not f.is_file()]
    if missing:
        raise SystemExit(
            "DPO datasets are not generated yet. Commit the canonical geography source "
            "first; the generation milestone follows. Missing: " + ", ".join(missing)
        )
    subprocess.run([sys.executable, "scripts/validate_datasets.py", "dpo"], cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
