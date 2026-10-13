"""Train the one BPE tokenizer shared by the complete checkpoint lineage."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from tokenizers import Tokenizer, decoders, normalizers, pre_tokenizers, processors
from tokenizers.models import BPE
from tokenizers.trainers import BpeTrainer
from transformers import PreTrainedTokenizerFast

from .chat_template import CHAT_TEMPLATE
from .constants import (
    BOS_TOKEN,
    EOS_TOKEN,
    PAD_TOKEN,
    SPECIAL_TOKENS,
    UNK_TOKEN,
)
from .data import require_file, validate_eos_tokenizer


def train_tokenizer(
    input_path: str | Path,
    output_path: str | Path,
    *,
    vocab_size: int = 4096,
    min_frequency: int = 2,
    model_max_length: int = 1024,
    force: bool = False,
) -> PreTrainedTokenizerFast:
    """Train and save a byte-level BPE tokenizer on prepared pretraining text."""

    source = require_file(input_path, "prepared tokenizer-training corpus")
    destination = Path(output_path)
    if destination.is_dir() and not force:
        required = (destination / "tokenizer.json", destination / "tokenizer_config.json")
        if all(path.is_file() for path in required):
            # A completed tokenizer is safe to reuse and avoids retraining it
            # accidentally when a learner reruns step 1.3.  Use --force when
            # intentionally changing the tokenizer.
            tokenizer = PreTrainedTokenizerFast.from_pretrained(
                destination, local_files_only=True
            )
            validate_eos_tokenizer(tokenizer)
            existing_length = int(getattr(tokenizer, "model_max_length", 0) or 0)
            if existing_length != model_max_length:
                raise ValueError(
                    f"Existing tokenizer at {destination} has model_max_length={existing_length}, "
                    f"requested {model_max_length}. Use --force to intentionally retrain it."
                )
            print(f"Reusing existing tokenizer: {destination}")
            return tokenizer
    if destination.exists() and any(destination.iterdir() if destination.is_dir() else [destination]):
        if force and destination.is_dir():
            shutil.rmtree(destination)
        else:
            raise FileExistsError(
                f"Tokenizer output exists but is incomplete: {destination}. "
                "Remove it explicitly or rerun with --force."
            )
    destination.mkdir(parents=True, exist_ok=True)

    # Byte-level BPE can represent arbitrary input without a giant vocabulary.
    # NFKC normalization keeps visually equivalent Unicode forms consistent.
    backend = Tokenizer(BPE(unk_token=UNK_TOKEN))
    backend.normalizer = normalizers.NFKC()
    backend.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    backend.decoder = decoders.ByteLevel()
    trainer = BpeTrainer(
        vocab_size=vocab_size,
        min_frequency=min_frequency,
        special_tokens=SPECIAL_TOKENS,
        show_progress=True,
    )
    backend.train([str(source)], trainer)

    # Plain corpus encoding gets BOS/EOS automatically.  Chat serialization
    # already emits its own BOS and per-turn EOS tokens via CHAT_TEMPLATE.
    backend.post_processor = processors.TemplateProcessing(
        single=f"{BOS_TOKEN} $A {EOS_TOKEN}",
        pair=f"{BOS_TOKEN} $A {EOS_TOKEN} $B:1 {EOS_TOKEN}:1",
        special_tokens=[
            (BOS_TOKEN, backend.token_to_id(BOS_TOKEN)),
            (EOS_TOKEN, backend.token_to_id(EOS_TOKEN)),
        ],
    )
    tokenizer = PreTrainedTokenizerFast(
        tokenizer_object=backend,
        bos_token=BOS_TOKEN,
        eos_token=EOS_TOKEN,
        pad_token=PAD_TOKEN,
        unk_token=UNK_TOKEN,
        additional_special_tokens=[token for token in SPECIAL_TOKENS if token not in {BOS_TOKEN, EOS_TOKEN, PAD_TOKEN, UNK_TOKEN}],
        model_max_length=model_max_length,
        clean_up_tokenization_spaces=False,
    )
    tokenizer.chat_template = CHAT_TEMPLATE
    tokenizer.padding_side = "right"
    validate_eos_tokenizer(tokenizer)
    tokenizer.save_pretrained(destination)
    return tokenizer


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Train sampleLLM's byte-level BPE tokenizer")
    parser.add_argument("--input", required=True, help="Prepared pretraining train.txt")
    parser.add_argument("--output", required=True, help="New tokenizer directory")
    parser.add_argument("--vocab-size", type=int, default=4096)
    parser.add_argument("--min-frequency", type=int, default=2)
    parser.add_argument("--model-max-length", type=int, default=1024)
    parser.add_argument(
        "--force",
        action="store_true",
        help="Explicitly delete and retrain an existing tokenizer directory",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    tokenizer = train_tokenizer(
        args.input,
        args.output,
        vocab_size=args.vocab_size,
        min_frequency=args.min_frequency,
        model_max_length=args.model_max_length,
        force=args.force,
    )
    print(f"Tokenizer saved: {args.output}")
    print(f"Vocabulary size: {len(tokenizer)}")
    print("This tokenizer identity must remain fixed for all later stages.")


if __name__ == "__main__":
    main()
