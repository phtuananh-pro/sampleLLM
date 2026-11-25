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

def run(script,*args):
    command=[sys.executable,str(ROOT/"scripts"/script),*args]
    print("+"," ".join(command),flush=True)
    subprocess.run(command,cwd=ROOT,check=True)

def main():
    ap=argparse.ArgumentParser(description="Prepare all geography training stages; never download Wikipedia or FineWeb")
    ap.add_argument("--profile",choices=["test","full"],default="full")
    ap.add_argument("--seed",type=int,default=42)
    ap.add_argument("--countries",nargs="+",choices=("FR","VN","US"),default=["FR","VN","US"],
                    help="curated country codes to prepare (default: FR VN US)")
    ap.add_argument("--force",action="store_true",help="regenerate derived files, not source or checkpoints")
    a=ap.parse_args()
    countries,_=load_snapshot()
    print(f"Validated {len(countries)} source articles; preparing curated datasets for {', '.join(a.countries)}",flush=True)
    common=["--profile",a.profile,"--seed",str(a.seed)]
    run("build_wikipedia_datasets.py","--stage","all",*common,"--countries",*a.countries)
    run("build_cpt_corpus.py",*common)
    run("validate_datasets.py","all","--countries",*a.countries)
    print("Prepared CPT, SFT, DPO and evaluation datasets. No external download needed.",flush=True)

if __name__=="__main__":
    main()
