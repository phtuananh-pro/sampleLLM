#!/usr/bin/env python3
from __future__ import annotations
import argparse
import math
import subprocess
import sys
from pathlib import Path

try:
    from guide_dataset import load_posttraining
except ModuleNotFoundError:
    from scripts.guide_dataset import load_posttraining

try:
    from build_sft_dataset import guide_percent
except ModuleNotFoundError:
    from scripts.build_sft_dataset import guide_percent

ROOT = Path(__file__).resolve().parents[1]

def run(script: str, *args: str) -> None:
    subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args], cwd=ROOT, check=True)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["full", "test"], default="full")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument(
        "--guide-percent",
        type=guide_percent,
        default=100,
        help="guide share by record count, from 0 to 100 (default: 100)",
    )
    args = parser.parse_args()
    force = ["--force"] if args.force else []
    guide_bundle = load_posttraining("sft")
    if args.guide_percent < 100:
        if args.guide_percent == 0:
            public_train = 1500 if args.profile == "full" else 12
            public_val = 100 if args.profile == "full" else 4
        else:
            public_train = max(1, math.ceil(guide_bundle.train_count * (100 - args.guide_percent) / args.guide_percent))
            public_val = max(1, math.ceil(guide_bundle.validation_count * (100 - args.guide_percent) / args.guide_percent))
        run(
            "prepare_posttraining_public.py",
            "sft",
            "--profile",
            args.profile,
            "--train-count",
            str(public_train),
            "--validation-count",
            str(public_val),
            *force,
        )
    else:
        print("SFT guide-percent=100: skipping Smol-SmolTalk preparation")
    run("build_sft_dataset.py", "--guide-percent", str(args.guide_percent), "--seed", str(args.seed), *force)
    run("validate_datasets.py", "sft")

if __name__ == "__main__":
    main()
