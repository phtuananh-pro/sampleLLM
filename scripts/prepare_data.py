#!/usr/bin/env python3
"""ONE reader command: derive CPT/SFT/DPO/eval datasets from committed knowledge."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from scripts.wikipedia_knowledge import load_snapshot
from scripts.world_datasets import resolve_countries

# Execute a preparation step using the same Python environment and stop on any subprocess failure.
def run(script,*args):
    command=[sys.executable,str(ROOT/"scripts"/script),*args]
    print("+"," ".join(command),flush=True)
    subprocess.run(command,cwd=ROOT,check=True)

# FMg V.1-V.4, V.6: orchestrate snapshot validation, country selection, dataset export, CPT corpus construction and training-format validation before any optimizer updates.
def main():
    ap=argparse.ArgumentParser(description="Prepare all geography training stages; never download Wikipedia or FineWeb")
    ap.add_argument("--profile",choices=["test","full"],default="full")
    ap.add_argument("--seed",type=int,default=42)
    ap.add_argument("--countries",nargs="+",default=["FR","VN","US"],
                    help="ISO country codes or all (default: FR VN US)")
    ap.add_argument("--context-length", type=int, default=512)
    ap.add_argument("--force",action="store_true",help="regenerate derived files, not source or checkpoints")
    a=ap.parse_args()
    countries,_=load_snapshot()
    selected=resolve_countries(a.countries)
    print(f"Validated {len(countries)} source articles; preparing curated datasets for {', '.join(selected)}",flush=True)
    common=["--profile",a.profile,"--seed",str(a.seed)]
    run("build_wikipedia_datasets.py","--stage","all",*common,"--countries",*selected)
    run("build_cpt_corpus.py",*common)
    run("validate_datasets.py","all","--countries",*selected,"--context-length",str(a.context_length))
    print("Prepared CPT, SFT, DPO and evaluation datasets. No external download needed.",flush=True)

if __name__=="__main__":
    main()
