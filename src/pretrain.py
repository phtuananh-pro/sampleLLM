"""Stage 0: random Llama + prepared text -> learned base checkpoint.

This file intentionally exposes the inputs, packing, next-token loss, Trainer
arguments, evaluation, and final checkpoint export.  The Transformer layers are
standard Hugging Face Llama layers because Part V is about the lifecycle around
the mechanism, not a second implementation of Part IV.
"""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from transformers import (
    AutoTokenizer,
    DataCollatorForLanguageModeling,
    Trainer,
    TrainingArguments,
)

from .checkpoint_info import print_checkpoint_summary
from .checkpoint_manifest import write_manifest
from .data import pack_causal_file, require_file
from .model import create_random_model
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


def format_elapsed(seconds: float) -> str:
    """Format wall-clock duration for learner-facing training summaries."""

    total = max(0, int(seconds))
    hours, remainder = divmod(total, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def run(args: argparse.Namespace) -> Path:
    """Execute pretraining and return the independently loadable base checkpoint."""

    started_at = time.perf_counter()
    began_at = clock_timestamp()
    print(f"[{began_at}] BASE stage preparing datasets and model", flush=True)
    if args.log_steps < 1:
        raise ValueError("--log-steps must be >= 1")
    seed_everything(args.seed)
    tokenizer_path = Path(args.tokenizer)
    if not tokenizer_path.is_dir():
        raise FileNotFoundError(f"Missing trained tokenizer: {tokenizer_path}")
    require_file(args.config, "model config")
    train_path = require_file(args.train_data, "prepared pretraining data")
    validation_path = require_file(args.validation_data, "prepared pretraining validation data")
    output, trainer_dir = prepare_output(args.output)

    tokenizer = AutoTokenizer.from_pretrained(tokenizer_path, local_files_only=True)
    model = create_random_model(args.config, tokenizer)
    context = min(args.block_size or model.config.max_position_embeddings, model.config.max_position_embeddings)

    # The prepared text is converted to one continuous token stream and packed
    # into fixed blocks.  Packing is streamed in bounded chunks and persisted
    # as an Arrow dataset; loading all 95M tokens into a Python list can require
    # several gigabytes of temporary memory.  DataCollatorForLanguageModeling
    # copies input IDs to labels, shifted internally for next-token loss.
    dataset_cache = trainer_dir / "dataset-cache"
    dataset_cache.mkdir(parents=True, exist_ok=True)
    train_dataset = pack_causal_file(
        tokenizer,
        train_path,
        context,
        max_blocks=args.max_train_examples,
        cache_dir=dataset_cache,
    )
    validation_dataset = pack_causal_file(
        tokenizer,
        validation_path,
        context,
        max_blocks=args.max_eval_examples,
        cache_dir=dataset_cache,
    )

    print("\nINPUT CHECKPOINT + DATASET / TRAINING SIGNAL => OUTPUT CHECKPOINT")
    print("random initialization + next-token prediction on prepared text => 01_base")
    print_checkpoint_summary(
        output,
        model,
        heading="INPUT CHECKPOINT (RANDOM INITIALIZATION)",
        manifest={"stage": "random initialization", "parent_checkpoint": None},
        extra={"training_examples": len(train_dataset), "training_signal": "next-token loss"},
    )

    training_args = TrainingArguments(
        output_dir=str(trainer_dir),
        per_device_train_batch_size=args.batch_size,
        per_device_eval_batch_size=args.eval_batch_size,
        gradient_accumulation_steps=args.gradient_accumulation_steps,
        learning_rate=args.learning_rate,
        num_train_epochs=args.epochs,
        max_steps=args.max_steps,
        weight_decay=args.weight_decay,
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
    )
    print(
        f"[{clock_timestamp()}] BASE configuration | device={training_args.device} | "
        f"train_blocks={len(train_dataset):,} | validation_blocks={len(validation_dataset):,} | "
        f"batch={args.batch_size} | accumulation={args.gradient_accumulation_steps} | "
        f"max_steps={args.max_steps} | epochs={args.epochs:g} | "
        f"lr={args.learning_rate:g} | log_every={args.log_steps} steps",
        flush=True,
    )
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=validation_dataset,
        data_collator=DataCollatorForLanguageModeling(tokenizer=tokenizer, mlm=False),
        processing_class=tokenizer,
        callbacks=[TrainingProgressCallback("base")],
    )

    initial_eval = trainer.evaluate()
    train_result = trainer.train()
    final_eval = trainer.evaluate()
    metrics = {}
    metrics.update(useful_metrics(initial_eval, prefix="initial"))
    metrics.update(useful_metrics(train_result.metrics, prefix="train"))
    metrics.update(useful_metrics(final_eval, prefix="final"))

    # Trainer's temporary state remains outside the conceptual checkpoint.  The
    # exported directory contains only complete model/tokenizer state + lineage.
    trainer.save_model(str(output))
    tokenizer.save_pretrained(output)
    manifest = write_manifest(
        output,
        stage="pretraining",
        parent=None,
        dataset=train_path,
        seed=args.seed,
        training_examples=len(train_dataset),
        training_steps=trainer.state.global_step,
        metrics=metrics,
        model=trainer.model,
        tokenizer=tokenizer,
        training_arguments={
            "objective": "causal next-token prediction",
            "block_size": context,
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
            "saved": output,
        },
    )
    print(f"[{clock_timestamp()}] BASE stage completed | total elapsed (including data packing/evaluation/save): {format_duration(time.perf_counter() - started_at)} | output={output}", flush=True)
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Pretrain a random tiny Llama base model")
    parser.add_argument("--config", required=True)
    parser.add_argument("--tokenizer", required=True)
    parser.add_argument("--train-data", required=True)
    parser.add_argument("--validation-data", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--block-size", type=int)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--eval-batch-size", type=int, default=8)
    parser.add_argument("--gradient-accumulation-steps", type=int, default=1)
    parser.add_argument("--learning-rate", type=float, default=3e-4)
    parser.add_argument("--weight-decay", type=float, default=0.1)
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
