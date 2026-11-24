#!/usr/bin/env python3
"""ONE command for readers: prepare Base, SFT, DPO and held-out eval data.

Requires only the committed Wikipedia Markdown knowledge base + country index.
Downloads only the pinned FineWeb-Edu subset. Never downloads Wikipedia,
generates fresh facts, launches training, or modifies checkpoints.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.wikipedia_knowledge import load_snapshot


def run(script: str, *args: str) -> None:
    command = [sys.executable, str(ROOT / "scripts" / script), *args]
    print("+", " ".join(command), flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Prepare all sampleLLM geography training datasets")
    ap.add_argument("--profile", choices=["test", "full"], default="full")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--geography-share", type=float, default=0.10,
                    help="advisory target; Wikipedia passages are not repeated")
    ap.add_argument("--force", action="store_true", help="force redownload of FineWeb-Edu only")
    args = ap.parse_args()
    countries, kb = load_snapshot()
    print(f"Using {len(countries)} committed Wikipedia articles (snapshot complete)")
    options = ["--profile", args.profile, "--seed", str(args.seed)]
    run("build_wikipedia_datasets.py", "--stage", "all", *options)
    run("prepare_base_public.py", *options, *(["--force"] if args.force else []))
    run("build_base_dataset.py", *options, "--geography-share", str(args.geography_share))
    run("validate_datasets.py", "all")
    print("Datasets ready. Inspect samples before calling the Base/SFT/DPO trainers.")


if __name__ == "__main__":
    main()
