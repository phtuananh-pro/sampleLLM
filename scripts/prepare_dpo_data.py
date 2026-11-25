#!/usr/bin/env python3
"""Generate and validate DPO using the committed Wikipedia snapshot."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--profile", choices=["test", "full"], default="full")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--countries", nargs="+", choices=("FR", "VN", "US"), default=["FR", "VN", "US"])
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    common = ["--profile", args.profile, "--seed", str(args.seed)]
    for script, arguments in [
        ("build_wikipedia_datasets.py", ["--stage", "dpo", *common, "--countries", *args.countries]),
        ("build_wikipedia_datasets.py", ["--stage", "eval", *common, "--countries", *args.countries]),
        ("validate_datasets.py", ["dpo", "--countries", *args.countries]),
    ]:
        command = [sys.executable, str(ROOT / "scripts" / script), *arguments]
        print("+", " ".join(command), flush=True)
        subprocess.run(command, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
