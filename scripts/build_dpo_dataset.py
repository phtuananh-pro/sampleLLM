#!/usr/bin/env python3
"""Build the guide-dominant DPO mixture."""
from pathlib import Path
import argparse, json, random
try:
    from dataset_utils import MIXTURE_GENERATOR_VERSION, atomic_json, read_jsonl, write_jsonl
    from guide_dataset import bundle_fingerprint, load_eval, load_posttraining
except ModuleNotFoundError:  # imported as scripts.build_dpo_dataset in tests
    from scripts.dataset_utils import MIXTURE_GENERATOR_VERSION, atomic_json, read_jsonl, write_jsonl
    from scripts.guide_dataset import bundle_fingerprint, load_eval, load_posttraining

ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--seed", type=int, default=42); parser.add_argument("--force", action="store_true"); args = parser.parse_args()
    base = ROOT / "data/dpo"
    existing_path = base / "dataset_manifest.json"
    if not args.force and existing_path.is_file() and (base / "train.jsonl").is_file() and (base / "validation.jsonl").is_file():
        try:
            existing = json.loads(existing_path.read_text(encoding="utf-8"))
            public_manifest = json.loads((base / "public/source_manifest.json").read_text(encoding="utf-8"))
            if (
                existing.get("generator_version") == MIXTURE_GENERATOR_VERSION
                and existing.get("guide_bundle_fingerprint") == bundle_fingerprint()
                and existing.get("public_revision") == public_manifest.get("revision")
                and existing.get("seed") == args.seed
            ):
                print("Reusing valid DPO mixture")
                return
        except (OSError, json.JSONDecodeError):
            pass
    guide_bundle = load_posttraining("dpo")
    guide_train, guide_val = list(guide_bundle.train), list(guide_bundle.validation)
    public_train, public_val = read_jsonl(base / "public/train.jsonl"), read_jsonl(base / "public/validation.jsonl")
    rng = random.Random(args.seed)
    rng.shuffle(guide_train); rng.shuffle(public_train); rng.shuffle(guide_val); rng.shuffle(public_val)
    public_train = public_train[:max(1, len(guide_train) // 4)]
    public_val = public_val[:max(1, len(guide_val) // 4)]
    train, validation = guide_train + public_train, guide_val + public_val
    random.Random(args.seed + 1).shuffle(train); random.Random(args.seed + 2).shuffle(validation)
    write_jsonl(base / "train.jsonl", train); write_jsonl(base / "validation.jsonl", validation)
    total = len(train); val_total = len(validation)
    source_manifest = json.loads((base / "public/source_manifest.json").read_text(encoding="utf-8"))
    eval_count = len(load_eval())
    atomic_json(base / "dataset_manifest.json", {
        "stage": "dpo", "seed": args.seed, "guide_bundle_fingerprint": bundle_fingerprint(),
        "guide_bundle_source_stage": guide_bundle.source_stage,
        "guide_train_source_file": str(guide_bundle.train_path.relative_to(ROOT)),
        "guide_validation_source_file": str(guide_bundle.validation_path.relative_to(ROOT)),
        "generator_version": MIXTURE_GENERATOR_VERSION, "public_dataset": source_manifest.get("dataset"),
        "public_revision": source_manifest.get("revision"), "public_train": len(public_train),
        "guide_train": len(guide_train), "train": total, "public_validation": len(public_val),
        "guide_validation": len(guide_val), "validation": val_total,
        "realized_guide_share": len(guide_train) / max(1, total),
        "realized_public_share": len(public_train) / max(1, total),
        "realized_guide_validation_share": len(guide_val) / max(1, val_total),
        "held_out_eval_count": eval_count,
    })
    print(f"DPO: {len(guide_train)} guide + {len(public_train)} public = {total} train; {val_total} validation; {eval_count} held-out eval")

if __name__ == "__main__":
    main()
