#!/usr/bin/env python3
"""Verify the one-time, committed Wikipedia article snapshot (stdlib only)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.wikipedia_knowledge import KNOWLEDGE, COUNTRIES, load_snapshot


def main() -> None:
    ap = argparse.ArgumentParser(description="Check committed Wikipedia source integrity")
    ap.add_argument("--root", type=Path, default=KNOWLEDGE)
    ap.add_argument("--countries", type=Path, default=COUNTRIES)
    args = ap.parse_args()
    rows, manifest = load_snapshot(args.root, args.countries)
    print(f"OK Wikipedia knowledge base: {len(rows)} complete revision-pinned country articles")
    print(f"Transform: {manifest.get('transform')}; license: {manifest['license']}")
    print(f"Source index: {manifest['country_source_sha256']}")


if __name__ == "__main__":
    main()
