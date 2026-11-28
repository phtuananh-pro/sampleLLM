"""Compare fixed-weight pretrained, CPT, SFT and DPO geography outputs."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from typing import Any

from transformers import AutoTokenizer

from .checkpoint_manifest import validate_checkpoint, validate_lineage
from .data import load_jsonl
from .infer import choose_device, generate_reply, resolve_inference_mode
from .model import load_checkpoint, training_dtype


STAGES = (("PRETRAINED", "00_pretrained"), ("CPT", "01_cpt"), ("SFT", "02_sft"), ("DPO", "03_dpo"))


# Configure the output stream for Unicode country names and generated text, including on Windows.
def configure_stdout_utf8(stream=None):
    """Keep Unicode country names and generated emoji printable on Windows."""
    target = stream if stream is not None else sys.stdout
    reconfigure = getattr(target, "reconfigure", None)
    if reconfigure is not None:
        reconfigure(encoding="utf-8", errors="replace")


# FMg V.7: compute a simple expected-word overlap signal; it is not a factual correctness or semantic equivalence metric.
def point_coverage(text: str, points: list[str]) -> str:
    """Return a deliberately simple, non-authoritative word-overlap diagnostic."""

    answer_words = set(re.findall(r"[a-z0-9]+", text.lower()))
    covered = 0
    for point in points:
        words = {word for word in re.findall(r"[a-z0-9]+", point.lower()) if len(word) > 3}
        if words and len(words & answer_words) / len(words) >= 0.5:
            covered += 1
    return f"{covered}/{len(points)} required-point phrases (word-overlap diagnostic only)"


# FMg V.7: generate answers for shared prompts from the valid checkpoint lineage under comparable decoding settings and inspect differences between stages.
def run_comparison(
    checkpoint_paths: list[str | Path],
    eval_data: str | Path,
    *,
    max_prompts: int | None = None,
    max_new_tokens: int = 100,
    device: str = "auto",
) -> list[dict[str, Any]]:
    """Generate stage-by-stage outputs and return them for tests or other readers."""

    configure_stdout_utf8()
    validate_lineage(checkpoint_paths)
    records = load_jsonl(eval_data)
    if max_prompts is not None:
        records = records[:max_prompts]
    if any(record.get("training_use") is not False for record in records):
        raise ValueError("Evaluation records must be explicitly held out with training_use=false")

    results = [{"record": record, "outputs": {}} for record in records]
    target_device = choose_device(device)
    # Load one stage at a time so comparison remains practical on modest memory.
    for (label, _), checkpoint in zip(STAGES, checkpoint_paths, strict=True):
        manifest = validate_checkpoint(checkpoint)
        mode = resolve_inference_mode("auto", manifest["stage"])
        tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
        model = load_checkpoint(checkpoint, trainable=False, dtype=training_dtype(device)).to(target_device)
        for result in results:
            answer, stats = generate_reply(
                model,
                tokenizer,
                result["record"]["prompt"],
                mode=mode,
                max_new_tokens=max_new_tokens,
            )
            result["outputs"][label] = {"text": answer, "stats": stats, "mode": mode}
        del model

    for result in results:
        record = result["record"]
        prompt = "\n".join(
            f"{message['role'].upper()}: {message['content']}" for message in record["prompt"]
        )
        print("\n" + "=" * 80)
        print(f"PROMPT\n{prompt}")
        for label, _ in STAGES:
            text = result["outputs"][label]["text"] or "(special-token-only output)"
            mode = result["outputs"][label]["mode"]
            print(f"\n{label} (mode={mode})\n{text}")
            expected = record.get("expected_answer", record.get("reference_answer", ""))
            expected_names = record.get("expected_answers") or ([expected] if expected else [])
            matched = any(name.casefold() in text.casefold() for name in expected_names if name)
            print(f"Expected-answer string match (heuristic): {matched}")
        print(f"\nREFERENCE\n{record.get('reference_answer', '')}")
        print("Humor: requires independent human judgment")
    print("\nThis comparison is an educational diagnostic, not a benchmark or model-judge score.")
    return results


# Expose checkpoint paths, evaluation data and decoding limits for the stage comparison CLI.
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Compare sampleLLM's learned stages")
    parser.add_argument("--pretrained", default="checkpoints/00_pretrained")
    parser.add_argument("--cpt", default="checkpoints/01_cpt")
    parser.add_argument("--sft", default="checkpoints/02_sft")
    parser.add_argument("--assistant", default="checkpoints/03_dpo")
    parser.add_argument("--eval-data", default="data/eval/geography_eval.jsonl")
    parser.add_argument("--max-prompts", type=int)
    parser.add_argument("--max-new-tokens", type=int, default=100)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    return parser


# Parse options, configure Unicode output and launch checkpoint comparison.
def main() -> None:
    configure_stdout_utf8()
    args = build_parser().parse_args()
    run_comparison(
        [args.pretrained, args.cpt, args.sft, args.assistant],
        args.eval_data,
        max_prompts=args.max_prompts,
        max_new_tokens=args.max_new_tokens,
        device=args.device,
    )


if __name__ == "__main__":
    main()
