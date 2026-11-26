"""Read-only first-pass diagnosis: compare chat formatting and actual SFT supervision.

No training, downloads, checkpoint writes or changes to the ordinary pipeline.
Run from the repository root with the existing local model weights.
"""
from __future__ import annotations

import argparse
import gc
import hashlib
import json
import tempfile
from datetime import datetime
from pathlib import Path

import torch

DEFAULT_CHECKPOINTS = [
    "checkpoints/00_pretrained", "checkpoints/01_cpt", "checkpoints/02_sft",
    "checkpoints/02_sft_run5_term10", "checkpoints/02_sft_run6_overfit",
]
FRAGMENTS = ["范冰", "新人玩家", "保驾护骥", "完整热", "dóla", "fetisch",
             "ForCanBeConverted", "APolynomial", "zwłaszc", "حارث", "�"]


def token_ids(value):
    if hasattr(value, "keys"):
        value = value["input_ids"]
    if hasattr(value, "tolist"):
        value = value.tolist()
    if value and isinstance(value[0], list):
        value = value[0]
    return [int(x) for x in value]


def token_info(tokenizer, token_id):
    return {"id": token_id, "raw": tokenizer.convert_ids_to_tokens(token_id),
            "decoded_individually": tokenizer.decode([token_id], skip_special_tokens=False)}


def token_score(logits, target, top_k=10):
    """Rank is one plus the number of strictly larger logits (ties share rank)."""
    logits = logits.float()
    probs = logits.softmax(dim=-1)
    k = min(top_k, logits.numel())
    values, indices = probs.topk(k)
    return {"probability": float(probs[target]), "rank": int((logits > logits[target]).sum()) + 1,
            "cross_entropy": float(-logits.log_softmax(dim=-1)[target]),
            "top": [{"id": int(i), "probability": float(v)}
                    for i, v in zip(indices.tolist(), values.tolist())]}


def labels_audit(batch, expected_ids, expected_labels):
    """Compare real Trainer batch to reconstructed labels; never infer labels from text."""
    ids = token_ids(batch["input_ids"])
    labels = token_ids(batch["labels"]) if "labels" in batch else None
    shifted = token_ids(batch["shift_labels"]) if "shift_labels" in batch else None
    expected_shifted = expected_labels[1:] + [-100]
    return {"input_ids": ids, "labels": labels, "shift_labels": shifted,
            "attention_mask": token_ids(batch["attention_mask"]) if "attention_mask" in batch else None,
            "input_ids_match": ids == expected_ids,
            "labels_match": labels == expected_labels if labels is not None else None,
            "shift_labels_match": shifted == expected_shifted if shifted is not None else None}


def chat_ids(tokenizer, messages, generation=True, **kwargs):
    return token_ids(tokenizer.apply_chat_template(
        messages, tokenize=True, add_generation_prompt=generation, **kwargs))


def render_cases(tokenizer, row):
    prompt = row["prompt"]
    text = "\n".join(m["content"] for m in prompt)
    return {"plain": token_ids(tokenizer(text, add_special_tokens=False)),
            "chat_native": chat_ids(tokenizer, prompt),
            "chat_prefilled_thinking": chat_ids(tokenizer, prompt, enable_thinking=False)}


@torch.inference_mode()
def generate_case(model, tokenizer, ids, stop_ids, max_new_tokens):
    inputs = torch.tensor([ids], device=model.device, dtype=torch.long)
    generated = model.generate(input_ids=inputs, attention_mask=torch.ones_like(inputs),
                               max_new_tokens=max_new_tokens, do_sample=False, num_beams=1,
                               eos_token_id=stop_ids, pad_token_id=tokenizer.pad_token_id,
                               repetition_penalty=1.0, no_repeat_ngram_size=0,
                               min_new_tokens=0, use_cache=True)
    new_ids = generated[0, len(ids):].tolist()
    decoded = tokenizer.decode(new_ids, skip_special_tokens=False)
    return {"input_ids": ids, "input_text": tokenizer.decode(ids, skip_special_tokens=False),
            "generated_ids": new_ids, "generated_text": decoded,
            "generated_tokens": [token_info(tokenizer, i) for i in new_ids],
            "stop_id": new_ids[-1] if new_ids and new_ids[-1] in stop_ids else None,
            "fragment_hits": [s for s in FRAGMENTS if s in decoded]}


@torch.inference_mode()
def analyze_checkpoint(model, tokenizer, row, max_new_tokens):
    from .infer import termination_token_ids

    cases = render_cases(tokenizer, row)
    full = chat_ids(tokenizer, row["prompt"] + row["completion"], generation=False)
    native = cases["chat_native"]
    prefilled = cases["chat_prefilled_thinking"]
    if full[:len(native)] != native:
        raise ValueError("Native generation prompt is not a prefix of full chat")
    end_id = tokenizer.convert_tokens_to_ids("<|im_end|>")
    end_positions = [i for i in range(len(native), len(full)) if full[i] == end_id]
    if not end_positions:
        raise ValueError("No assistant EOT in completion")
    end = end_positions[-1]
    inputs = torch.tensor([full], device=model.device, dtype=torch.long)
    logits = model(input_ids=inputs, attention_mask=torch.ones_like(inputs),
                   use_cache=False).logits[0]
    scores = []
    for pos in range(len(native), len(full)):
        item = token_info(tokenizer, full[pos])
        item.update(position=pos, prediction_position=pos-1,
                    **token_score(logits[pos-1], full[pos]))
        for top in item["top"]:
            top.update(token_info(tokenizer, top["id"]))
        scores.append(item)
    del logits
    cases["reference_answer_prefix"] = full[:end]
    stop_ids = termination_token_ids(tokenizer)
    output = {name: generate_case(model, tokenizer, ids, stop_ids, max_new_tokens)
              for name, ids in cases.items()}

    vocab_ids = set(tokenizer.get_vocab().values())
    special = {s: tokenizer.convert_tokens_to_ids(s) for s in
               ["<|endoftext|>", "<|im_start|>", "<|im_end|>", "<think>", "</think>"]}
    fragments = {s: token_ids(tokenizer(s, add_special_tokens=False)) for s in FRAGMENTS}
    observed = {i for case in output.values() for i in case["generated_ids"]}
    inspect_ids = sorted(set(special.values()) | observed |
                         {i for ids in fragments.values() for i in ids})
    input_weight = model.get_input_embeddings().weight
    output_weight = model.get_output_embeddings().weight
    rows = []
    for i in inspect_ids:
        if isinstance(i, int) and 0 <= i < min(input_weight.shape[0], output_weight.shape[0]):
            rows.append({**token_info(tokenizer, i),
                         "in_tokenizer_vocab": i in vocab_ids,
                         "input_norm": float(input_weight[i].float().norm()),
                         "output_norm": float(output_weight[i].float().norm())})
    return {"full_chat_ids": full, "native_prefix_length": len(native),
            "prefilled_prefix_matches": full[:len(prefilled)] == prefilled,
            "prefilled_prefix_length": len(prefilled), "eot_position": end,
            "teacher_forced": scores, "generation": output, "special_tokens": special,
            "fragment_encodings": fragments, "embedding_rows": rows,
            "input_output_weights_tied": input_weight.data_ptr() == output_weight.data_ptr(),
            "model_vocab_size": int(output_weight.shape[0]), "tokenizer_size": len(tokenizer),
            "generated_ids_missing_from_vocab": sorted(observed - vocab_ids)}


def inspect_real_trainer(checkpoint, row, device, context_length=512):
    """Instantiate the actual SFT trainer for one example; do not call train()."""
    from datasets import Dataset
    from transformers import AutoTokenizer
    from trl import SFTConfig
    from .data import prepare_sft_tokenized_example
    from .model import load_checkpoint, training_dtype
    from .train import TerminationWeightedSFTTrainer, build_parser, trainer_arguments

    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    model = load_checkpoint(checkpoint, trainable=True, dtype=training_dtype(device))
    model.config.use_cache = False
    if hasattr(model, "enable_input_require_grads"):
        model.enable_input_require_grads()
    expected = prepare_sft_tokenized_example(tokenizer, row, context_length)
    dataset = Dataset.from_list([row])
    with tempfile.TemporaryDirectory(prefix="samplellm-debug-") as temp:
        args = build_parser().parse_args(["--stage", "sft", "--device", device,
                                         "--gradient-accumulation-steps", "1",
                                         "--termination-loss-weight", "10"])
        config = SFTConfig(**trainer_arguments(args, Path(temp), 5e-5),
                           max_length=context_length, packing=False, completion_only_loss=True,
                           eos_token=tokenizer.eos_token)
        trainer = TerminationWeightedSFTTrainer(
            model=model, args=config, train_dataset=dataset, eval_dataset=dataset,
            processing_class=tokenizer, termination_token_id=expected["assistant_end_id"],
            termination_loss_weight=10.0)
        batch = next(iter(trainer.get_train_dataloader()))
        audit = labels_audit(batch, expected["input_ids"], expected["labels"])
        prepared = dict(trainer.train_dataset[0])
        audit["prepared_dataset_row"] = prepared
        audit["expected_labels"] = expected["labels"]
        audit["expected_input_ids"] = expected["input_ids"]
        audit["batch_keys"] = sorted(batch.keys())
        audit["eot_position"] = expected["assistant_end_position"]
        audit["token_rows"] = [
            {**token_info(tokenizer, i), "position": pos,
             "label": audit["labels"][pos] if audit["labels"] is not None else None,
             "expected_label": expected["labels"][pos] if pos < len(expected["labels"]) else None}
            for pos, i in enumerate(audit["input_ids"])]
        del batch, trainer
    del model
    return audit


def main():
    from .checkpoint_manifest import library_versions, read_manifest
    from .data import load_sft_dataset
    from .model import load_checkpoint, training_dtype
    from .infer import choose_device
    from transformers import AutoTokenizer

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoints", nargs="+", default=DEFAULT_CHECKPOINTS)
    parser.add_argument("--data", default="data/sft/train.jsonl")
    parser.add_argument("--example-index", type=int, default=0, help="zero-based row index")
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--max-new-tokens", type=int, default=32)
    parser.add_argument("--audit-trainer", action="store_true")
    parser.add_argument("--trainer-checkpoint", default="checkpoints/02_sft")
    parser.add_argument("--output")
    args = parser.parse_args()
    if args.example_index < 0 or args.max_new_tokens < 1:
        parser.error("example-index must be nonnegative and max-new-tokens positive")
    data = Path(args.data)
    rows = load_sft_dataset(data, args.example_index + 1)
    if args.example_index >= len(rows):
        parser.error("example-index outside dataset")
    row = rows[args.example_index]
    report = {"versions": library_versions(), "data": str(data),
              "data_sha256": hashlib.sha256(data.read_bytes()).hexdigest(),
              "example_index": args.example_index, "row": row, "checkpoints": {}}
    for checkpoint in args.checkpoints:
        print(f"Inspecting {checkpoint}", flush=True)
        if not Path(checkpoint).is_dir():
            report["checkpoints"][checkpoint] = {"missing": True}
            continue
        tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
        model = load_checkpoint(checkpoint, trainable=False, dtype=training_dtype(args.device))
        model.to(choose_device(args.device)).eval()
        result = analyze_checkpoint(model, tokenizer, row, args.max_new_tokens)
        result["manifest"] = read_manifest(checkpoint)
        report["checkpoints"][checkpoint] = result
        end = next(t for t in result["teacher_forced"] if t["position"] == result["eot_position"])
        print(f"EOT probability={end['probability']:.6g}; rank={end['rank']}", flush=True)
        del model, tokenizer
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
    if args.audit_trainer:
        print("Inspecting real TRL training batch (no optimization)", flush=True)
        report["actual_trainer_batch"] = inspect_real_trainer(args.trainer_checkpoint, row, args.device)
    output = Path(args.output or f"reports/debug_sft_{datetime.now():%Y-%m-%d_%H-%M-%S_%f}.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("x", encoding="utf-8") as stream:
        json.dump(report, stream, ensure_ascii=True, indent=2)
        stream.write("\n")
    print(f"Report: {output}", flush=True)


if __name__ == "__main__":
    main()
