#!/usr/bin/env python3
from __future__ import annotations
import argparse
import json
import subprocess
import sys
from pathlib import Path

try:
    from guide_dataset import load_posttraining, validate_bundle
except ModuleNotFoundError:
    from scripts.guide_dataset import load_posttraining, validate_bundle

ROOT = Path(__file__).resolve().parents[1]

def run(script: str, *args: str) -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args], cwd=ROOT, check=True)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["full", "test"], default="full")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    force = ["--force"] if args.force else []
    validate_bundle()
    guide_bundle = load_posttraining("dpo")
    public_train = max(2, round(guide_bundle.train_count * 0.25))
    public_val = max(1, round(guide_bundle.validation_count * 0.25))
    run("prepare_posttraining_public.py", "dpo", "--profile", args.profile, "--train-count", str(public_train), "--validation-count", str(public_val), *force)
    run("build_dpo_dataset.py", "--seed", str(args.seed), *force)
    run("validate_datasets.py", "dpo")

if __name__ == "__main__":
    main()
