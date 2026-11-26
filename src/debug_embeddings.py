"""Inspect the original Qwen embedding rows, without loading or training a model.

Exact identical output-head rows imply an unavoidable softmax probability
ceiling when the output head is frozen and bias-free. Near equality alone
does not prove such a ceiling.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

import torch
from safetensors import safe_open


BOUNDARIES = ["<|endoftext|>", "<|im_start|>", "<|im_end|>", "<think>", "</think>"]
COMPETITOR_TEXT = ["完整热", " dóla", " fetisch", " ForCanBeConverted", " zwłaszc"]


def stored_weight(checkpoint, key):
    """Read one tensor from local safetensors, preserving its stored precision."""
    for path in sorted(checkpoint.glob("model*.safetensors")):
        with safe_open(str(path), framework="pt", device="cpu") as handle:
            if key in handle.keys():
                return handle.get_tensor(key), path.name
    return None, None


@torch.no_grad()
def scan_row(weight, token_id, valid_ids, chunk_size=2048):
    """Compare a target row against every vocabulary row, including padding rows."""
    target = weight[token_id].float()
    norm = float(target.norm())
    scale = max(norm, 1e-12)
    exact_ids, close_001, close_01 = [], [], []
    nearest = []
    for offset in range(0, weight.shape[0], chunk_size):
        block = weight[offset:offset+chunk_size].float()
        diff = block - target
        distance = diff.norm(dim=1) / scale
        for mask, dest in ((diff.eq(0).all(dim=1), exact_ids),
                           (distance <= 0.001, close_001),
                           (distance <= 0.01, close_01)):
            dest.extend(offset + i for i in mask.nonzero().flatten().tolist())
        count = min(20, len(distance))
        values, indices = distance.topk(count, largest=False)
        nearest.extend((float(d), offset + int(i))
                       for d, i in zip(values.tolist(), indices.tolist()))
    nearest.sort()
    # Includes the target itself; bound applies to exact duplicates only.
    return {
        "norm": norm, "exact_count": len(exact_ids),
        "exact_valid_count": sum(i in valid_ids for i in exact_ids),
        "exact_ids": exact_ids,
        "exact_softmax_probability_upper_bound": 1.0 / len(exact_ids),
        "relative_l2_le_0_001_count": len(close_001),
        "relative_l2_le_0_01_count": len(close_01),
        "near_0_001_sample_ids": close_001[:30],
        "near_0_01_sample_ids": close_01[:30],
        "nearest": [{"id": i, "relative_l2": d} for d, i in nearest[:20]],
    }


def pair_measure(weight, a, b):
    x, y = weight[a].float(), weight[b].float()
    diff = x - y
    return {"left": a, "right": b, "exact_equal": bool(torch.equal(x, y)),
            "max_absolute_difference": float(diff.abs().max()),
            "l2_difference": float(diff.norm()),
            "cosine_similarity": float(torch.nn.functional.cosine_similarity(
                x[None], y[None], dim=1)[0])}


def audit(weight, special, valid_ids, competitors, chunk_size):
    # Scan each distinct boundary row only once.
    scans = {}
    for name, token_id in special.items():
        match = next((other for other in scans if
                      torch.equal(weight[token_id], weight[special[other]])), None)
        scans[name] = scans[match] if match is not None else scan_row(
            weight, token_id, valid_ids, chunk_size)
    boundary_ids = list(special.values())
    pairs = [pair_measure(weight, a, b)
             for index, a in enumerate(boundary_ids) for b in boundary_ids[index+1:]]
    pairs += [pair_measure(weight, special["<|im_end|>"], b) for b in competitors
              if 0 <= b < weight.shape[0]]
    return {"dtype": str(weight.dtype), "shape": list(weight.shape),
            "boundary_scans": scans, "pair_comparisons": pairs}


def main():
    from transformers import AutoTokenizer

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoint", default="checkpoints/00_pretrained")
    parser.add_argument("--output")
    parser.add_argument("--chunk-size", type=int, default=2048)
    args = parser.parse_args()
    if args.chunk_size < 1:
        parser.error("--chunk-size must be positive")
    checkpoint = Path(args.checkpoint)
    config = json.loads((checkpoint / "config.json").read_text(encoding="utf-8"))
    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    valid_ids = set(tokenizer.get_vocab().values())
    special = {s: tokenizer.convert_tokens_to_ids(s) for s in BOUNDARIES}
    competitors = sorted({i for fragment in COMPETITOR_TEXT for i in tokenizer.encode(fragment, add_special_tokens=False)})
    if any(i is None or i not in valid_ids or i == tokenizer.unk_token_id
           for i in special.values()):
        raise ValueError("Missing required Qwen boundary token")
    embedding, source = stored_weight(checkpoint, "model.language_model.embed_tokens.weight")
    if embedding is None:
        embedding, source = stored_weight(checkpoint, "model.embed_tokens.weight")
    if embedding is None:
        raise FileNotFoundError("Text embedding weight not found in local model*.safetensors")
    head, head_source = stored_weight(checkpoint, "lm_head.weight")
    if head is None:
        if not config.get("tie_word_embeddings"):
            raise ValueError("No stored output head and config does not specify tied weights")
        head, head_source = embedding, source
    if head.shape != embedding.shape or head.ndim != 2:
        raise ValueError("Unexpected input/output embedding shapes")
    # The previous debug report confirms runtime weight tying for all checkpoints.
    # Check the actual source bytes before any explicit dtype conversion.
    print("Scanning stored output embeddings on CPU...", flush=True)
    report = {"checkpoint": str(checkpoint), "special_tokens": special,
              "input_weight_file": source, "output_weight_file": head_source,
              "config_tie_word_embeddings": config.get("tie_word_embeddings"),
              "input_output_storage_shared": head is embedding,
              "input_output_values_equal": bool(torch.equal(head, embedding)),
              "stored_output": audit(head, special, valid_ids, competitors, args.chunk_size)}
    if head.dtype != torch.bfloat16:
        print("Scanning after BF16 conversion...", flush=True)
        report["bf16_output"] = audit(head.to(torch.bfloat16), special, valid_ids,
                                      competitors, args.chunk_size)
    else:
        report["bf16_note"] = "Stored output is already BF16; no additional conversion needed."
    for token, info in report["stored_output"]["boundary_scans"].items():
        print(f"{token}: exact={info['exact_count']}, "
              f"near(0.001)={info['relative_l2_le_0_001_count']}, "
              f"ceiling={info['exact_softmax_probability_upper_bound']:.8g}", flush=True)
    output = Path(args.output or f"reports/debug_embeddings_{datetime.now():%Y-%m-%d_%H-%M-%S_%f}.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    print(f"Report: {output}", flush=True)


if __name__ == "__main__":
    main()
