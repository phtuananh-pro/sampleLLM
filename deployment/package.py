"""Package the existing DPO adapter, never retrain or merge."""
import argparse
from pathlib import Path

from deployment.assets import ROOT, package, verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-manifest", type=Path,
                        default=ROOT / "checkpoints/00_pretrained/stage_manifest.json")
    parser.add_argument("--output", type=Path, default=ROOT / "deployment/artifacts/beta-001")
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.verify:
        print(verify(args.verify))
    else:
        print(package(args.output, args.base_manifest))


if __name__ == "__main__":
    main()
