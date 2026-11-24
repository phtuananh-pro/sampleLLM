"""Stage 1: base checkpoint + demonstrations -> supervised SFT checkpoint."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

from transformers import AutoTokenizer
from trl import SFTConfig, SFTTrainer

from .checkpoint_info import print_checkpoint_summary
from .checkpoint_manifest import (
    assert_same_tokenizer,
    validate_input_checkpoint,
    write_manifest,
)
from .data import load_sft_dataset, require_file
from .model import load_checkpoint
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


def run(args: argparse.Namespace) -> Path:
    """Full-fine-tune the base model on assistant completion tokens."""

    started = time.perf_counter()
    began_at = clock_timestamp()
    print(f"[{began_at}] SFT stage preparing datasets and model", flush=True)
    if args.log_steps < 1:
        raise ValueError("--log-steps must be >= 1")
    seed_everything(args.seed)
    checkpoint = Path(args.checkpoint)
    input_manifest = validate_input_checkpoint(checkpoint, "pretraining")
    train_path = require_file(args.train_data, "prepared SFT training data")
    validation_path = require_file(args.validation_data, "prepared SFT validation data")
    output, trainer_dir = prepare_output(args.output)

    tokenizer = AutoTokenizer.from_pretrained(checkpoint, local_files_only=True)
    model = load_checkpoint(checkpoint, trainable=True)
    tokenizer_length = int(getattr(tokenizer, "model_max_length", 0) or 0)
    if tokenizer_length != int(model.config.max_position_embeddings):
        raise ValueError(
            f"Tokenizer/model context mismatch: tokenizer={tokenizer_length}, "
            f"model={model.config.max_position_embeddings}"
        )
    model.config.use_cache = False
    train_dataset = load_sft_dataset(train_path, args.max_train_examples)
    validation_dataset = load_sft_dataset(validation_path, args.max_eval_examples)
    max_length = min(
        args.max_length or model.config.max_position_embeddings,
        model.config.max_position_embeddings,
    )

    print("\nINPUT CHECKPOINT + DATASET / TRAINING SIGNAL => OUTPUT CHECKPOINT")
    print("01_base + demonstrated assistant completions => 02_sft")
    print_checkpoint_summary(
        checkpoint,
        model,
        heading="INPUT CHECKPOINT",
        manifest=input_manifest,
        extra={"training_examples": len(train_dataset), "training_signal": "assistant completion loss"},
    )

    # Conversational prompt/completion records are intentionally passed to TRL
    # in structured form.  SFTTrainer applies the tokenizer's stored CHAT_TEMPLATE.
    # completion_only_loss masks the prompt: the demonstrated assistant answer,
    # not the user's question, supplies the supervised learning signal.
    config = SFTConfig(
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
        gradient_checkpointing=False,
        use_cache=False,
        max_length=max_length,
        packing=False,
        completion_only_loss=True,
        eos_token=tokenizer.eos_token,
    )
    print(
        f"[{clock_timestamp()}] SFT configuration | device={config.device} | "
        f"train_examples={len(train_dataset):,} | validation_examples={len(validation_dataset):,} | "
        f"batch={args.batch_size} | accumulation={args.gradient_accumulation_steps} | "
        f"max_steps={args.max_steps} | epochs={args.epochs:g} | log_every={args.log_steps} steps",
        flush=True,
    )
    trainer = SFTTrainer(
        model=model,
        args=config,
        train_dataset=train_dataset,
        eval_dataset=validation_dataset,
        processing_class=tokenizer,
        callbacks=[TrainingProgressCallback("sft")],
    )
    initial_eval = trainer.evaluate()
    train_result = trainer.train()
    final_eval = trainer.evaluate()
    metrics = {}
    metrics.update(useful_metrics(initial_eval, prefix="initial"))
    metrics.update(useful_metrics(train_result.metrics, prefix="train"))
    metrics.update(useful_metrics(final_eval, prefix="final"))

    trainer.save_model(str(output))
    tokenizer.save_pretrained(output)
    assert_same_tokenizer(checkpoint, output)
    manifest = write_manifest(
        output,
        stage="sft",
        parent=checkpoint,
        dataset=train_path,
        seed=args.seed,
        training_examples=len(train_dataset),
        training_steps=trainer.state.global_step,
        metrics=metrics,
        model=trainer.model,
        tokenizer=tokenizer,
        training_arguments={
            "objective": "supervised assistant completion loss",
            "completion_only_loss": True,
            "full_fine_tuning": True,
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
            "saved": output,
        },
    )
    print(
        f"[{clock_timestamp()}] SFT stage completed | "
        f"total elapsed (including preparation/evaluation/save): "
        f"{format_duration(time.perf_counter() - started)} | output={output}",
        flush=True,
    )
    return output


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Supervised fine-tune the sampleLLM base checkpoint")
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--train-data", required=True)
    parser.add_argument("--validation-data", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--max-length", type=int)
    parser.add_argument("--batch-size", type=int, default=4)
    parser.add_argument("--eval-batch-size", type=int, default=4)
    parser.add_argument("--gradient-accumulation-steps", type=int, default=1)
    parser.add_argument("--learning-rate", type=float, default=5e-5)
    parser.add_argument("--weight-decay", type=float, default=0.0)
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
