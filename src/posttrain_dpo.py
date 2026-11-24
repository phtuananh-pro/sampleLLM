"""Stage 2: SFT policy + ranked answers -> preference-shaped assistant.

The trainable policy and frozen reference both begin as exact loads of 02_sft.
DPO changes only the policy.  Passing the reference explicitly avoids hiding
this key educational relationship inside trainer convenience behavior.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path
from typing import Any

from transformers import AutoTokenizer
from trl import DPOConfig, DPOTrainer

from .checkpoint_info import print_checkpoint_summary
from .checkpoint_manifest import (
    assert_same_tokenizer,
    validate_input_checkpoint,
    write_manifest,
)
from .data import load_dpo_dataset, require_file
from .model import count_parameters, load_checkpoint
from .training_utils import (
    cleanup_trainer_dir,
    prepare_output,
    resolve_use_cpu,
    seed_everything,
    useful_metrics,
    TrainingProgressCallback,
    clock_timestamp,
    format_duration,
)


def load_frozen_reference_model(checkpoint: str | Path) -> Any:
    """Load the SFT checkpoint as an eval-only policy with no trainable weights."""

    reference = load_checkpoint(checkpoint, trainable=False)
    reference.requires_grad_(False)
    reference.eval()
    return reference


def reference_is_frozen(reference: Any) -> bool:
    """Make the DPO reference-policy invariant directly testable."""

    return not reference.training and all(not parameter.requires_grad for parameter in reference.parameters())


def run(args: argparse.Namespace) -> Path:
    """Optimize the policy toward chosen answers relative to a fixed reference."""

    started = time.perf_counter()
    began_at = clock_timestamp()
    print(f"[{began_at}] DPO stage preparing datasets and model", flush=True)
    if args.log_steps < 1:
        raise ValueError("--log-steps must be >= 1")
    seed_everything(args.seed)
    checkpoint = Path(args.checkpoint)
    input_manifest = validate_input_checkpoint(checkpoint, "sft")
    train_path = require_file(args.train_data, "prepared DPO training data")
    validation_path = require_file(args.validation_data, "prepared DPO validation data")
    output, trainer_dir = prepare_output(args.output)

    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    policy = load_checkpoint(checkpoint, trainable=True)
    tokenizer_length = int(getattr(tokenizer, "model_max_length", 0) or 0)
    if tokenizer_length != int(policy.config.max_position_embeddings):
        raise ValueError(
            f"Tokenizer/model context mismatch: tokenizer={tokenizer_length}, "
            f"model={policy.config.max_position_embeddings}"
        )
    reference = load_frozen_reference_model(checkpoint)
    policy.config.use_cache = False
    reference.config.use_cache = False
    if not reference_is_frozen(reference):
        raise RuntimeError("DPO reference policy must be frozen before training")
    _, reference_trainable = count_parameters(reference)

    train_dataset = load_dpo_dataset(train_path, args.max_train_examples)
    validation_dataset = load_dpo_dataset(validation_path, args.max_eval_examples)
    max_length = min(
        args.max_length or policy.config.max_position_embeddings,
        policy.config.max_position_embeddings,
    )

    print("\nINPUT CHECKPOINT + DATASET / TRAINING SIGNAL => OUTPUT CHECKPOINT")
    print("02_sft policy + chosen/rejected preferences + frozen 02_sft reference => 03_dpo")
    print_checkpoint_summary(
        checkpoint,
        policy,
        heading="INPUT CHECKPOINT",
        manifest=input_manifest,
        extra={
            "training_examples": len(train_dataset),
            "training_signal": "DPO chosen-vs-rejected preference",
            "reference_policy": f"frozen copy of {checkpoint}",
            "reference_trainable_parameters": reference_trainable,
        },
    )

    # TRL applies the same tokenizer chat template to prompt/chosen/rejected.
    # beta controls how strongly the policy is regularized toward the frozen SFT
    # reference while increasing the chosen answer's relative log probability.
    config = DPOConfig(
        output_dir=str(trainer_dir),
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=args.eval_batch_size,
        gradient_accumulation_steps=args.gradient_accumulation_steps,
        learning_rate=args.learning_rate,
        num_train_epochs=args.epochs,
        max_steps=args.max_steps,
        weight_decay=args.weight_decay,
        beta=args.beta,
        logging_steps=args.log_steps,
        logging_first_step=True,
        eval_strategy="no",
        save_strategy="no",
        report_to="none",
        seed=args.seed,
        data_seed=args.seed,
        use_cpu=resolve_use_cpu(args.device),
        dataloader_pin_memory=False,
        optim="adamw_torch",
        disable_tqdm=args.disable_tqdm,
        gradient_checkpointing=False,
        use_cache=False,
        max_length=max_length,
    )
    print(
        f"[{clock_timestamp()}] DPO configuration | device={config.device} | "
        f"train_examples={len(train_dataset):,} | validation_examples={len(validation_dataset):,} | "
        f"batch={args.batch_size} | accumulation={args.gradient_accumulation_steps} | "
        f"max_steps={args.max_steps} | epochs={args.epochs:g} | log_every={args.log_steps} steps",
        flush=True,
    )
    trainer = DPOTrainer(
        model=policy,
        ref_model=reference,
        args=config,
        train_dataset=train_dataset,
        eval_dataset=validation_dataset,
        processing_class=tokenizer,
        callbacks=[TrainingProgressCallback("dpo")],
    )
    initial_eval = trainer.evaluate()
    train_result = trainer.train()
    final_eval = trainer.evaluate()
    if not reference_is_frozen(reference):
        raise RuntimeError("DPO reference policy was unexpectedly made trainable")

    metrics = {}
    metrics.update(useful_metrics(initial_eval, prefix="initial"))
    metrics.update(useful_metrics(train_result.metrics, prefix="train"))
    metrics.update(useful_metrics(final_eval, prefix="final"))
    metrics["reference_trainable_parameters"] = 0

    trainer.save_model(str(output))
    tokenizer.save_pretrained(output)
    assert_same_tokenizer(checkpoint, output)
    manifest = write_manifest(
        output,
        stage="dpo",
        parent=checkpoint,
        dataset=train_path,
        seed=args.seed,
        training_examples=len(train_dataset),
        training_steps=trainer.state.global_step,
        metrics=metrics,
        model=trainer.model,
        tokenizer=tokenizer,
        training_arguments={
            "objective": "direct preference optimization",
            "policy_start": str(checkpoint),
            "reference_start": str(checkpoint),
            "reference_frozen": True,
            "full_fine_tuning": True,
            "beta": args.beta,
            "max_length": max_length,
            "batch_size": args.batch_size,
            "gradient_accumulation_steps": args.gradient_accumulation_steps,
            "learning_rate": args.learning_rate,
            "epochs": args.epochs,
            "max_steps": args.max_steps,
            "weight_decay": args.weight_decay,
        },
    )
    cleanup_trainer_dir(trainer_dir)
    print_checkpoint_summary(
        output,
        trainer.model,
        heading="OUTPUT CHECKPOINT",
        manifest=manifest,
        extra={
            "training_examples": len(train_dataset),
            "training_steps": trainer.state.global_step,
            "train_loss": metrics.get("train_train_loss"),
            "initial_eval_loss": metrics.get("initial_eval_loss"),
            "final_eval_loss": metrics.get("final_eval_loss"),
            "reference_trainable_parameters": 0,
            "saved": output,
        },
    )
    print(
        f"[{clock_timestamp()}] DPO stage completed | "
        f"total elapsed (including preparation/evaluation/save): "
        f"{format_duration(time.perf_counter() - started)} | output={output}",
        flush=True,
    )
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run DPO from the sampleLLM SFT checkpoint")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--train-data", required=True)
    parser.add_argument("--validation-data", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-length", type=int)
    parser.add_argument("--batch-size", type=int, default=2)
    parser.add_argument("--eval-batch-size", type=int, default=2)
    parser.add_argument("--gradient-accumulation-steps", type=int, default=1)
    parser.add_argument("--learning-rate", type=float, default=1e-6)
    parser.add_argument("--weight-decay", type=float, default=0.0)
    parser.add_argument("--beta", type=float, default=0.1)
    parser.add_argument("--epochs", type=float, default=1.0)
    parser.add_argument("--max-steps", type=int, default=-1)
    parser.add_argument("--log-steps", type=int, default=25, help="display timestamped optimizer-step progress every N steps (default: 25)")
    parser.add_argument("--max-train-examples", type=int)
    parser.add_argument("--max-eval-examples", type=int)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--device", choices=["auto", "cpu", "cuda"], default="auto")
    parser.add_argument("--disable-tqdm", action="store_true")
    return parser


def main() -> None:
    run(build_parser().parse_args())


if __name__ == "__main__":
    main()
