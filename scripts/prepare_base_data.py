#!/usr/bin/env python3
"""Stage Base preparation from a committed Wikipedia snapshot plus FineWeb-Edu."""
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
    ap = argparse.ArgumentParser(description="Prepare Wikipedia + FineWeb-Edu Base corpus")
    ap.add_argument("--profile", choices=["test", "full"], default="full")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--geography-share", type=float, default=0.10,
                    help="advisory target; Wikipedia paragraphs are never duplicated")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    # Fail BEFORE downloading FineWeb if the committed article KB is missing.
    rows, _ = load_snapshot()
    print(f"Validated committed Wikipedia snapshot: {len(rows)} country articles")
    common = ["--profile", args.profile, "--seed", str(args.seed)]
    run("build_wikipedia_datasets.py", "--stage", "base", *common)
    run("prepare_base_public.py", *common, *(["--force"] if args.force else []))
    run("build_base_dataset.py", *common, "--geography-share", str(args.geography_share))
    run("validate_datasets.py", "base")


if __name__ == "__main__":
    main()
