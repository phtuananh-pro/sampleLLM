"""Small, shared data helpers; stage-specific choices remain in each trainer.

The lifecycle is easier to inspect when JSONL loading and schema checks are
centralized, while packing, completion masking, and preference optimization
remain visibly owned by their respective training stages.
"""

from __future__ import annotations

import json
import hashlib
from pathlib import Path
from typing import Any, Iterable

from datasets import Dataset

from .chat_template import validate_messages


def require_file(path: str | Path, purpose: str) -> Path:
    """Return a resolved input file or fail with an educational message."""

    candidate = Path(path)
    if not candidate.is_file():
        raise FileNotFoundError(f"Missing {purpose}: {candidate}")
    return candidate


def load_jsonl(path: str | Path) -> list[dict[str, Any]]:
    """Load JSON Lines while reporting the exact malformed line."""

    source = require_file(path, "JSONL dataset")
    records: list[dict[str, Any]] = []
    with source.open(encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, start=1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError as error:
                raise ValueError(f"Invalid JSON in {source}:{line_number}: {error.msg}") from error
            if not isinstance(record, dict):
                raise ValueError(f"{source}:{line_number} must contain a JSON object")
            records.append(record)
    if not records:
        raise ValueError(f"Dataset is empty: {source}")
    return records


def load_text(path: str | Path) -> str:
    """Load a prepared corpus; training scripts never download data implicitly."""

    source = require_file(path, "prepared text corpus")
    text = source.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError(f"Text corpus is empty: {source}")
    return text


def validate_sft_record(record: dict[str, Any], location: str = "SFT record") -> None:
    """Validate prompt/completion structure expected by TRL's SFT trainer."""

    try:
        validate_messages(record.get("prompt"))
        validate_messages(record.get("completion"), allowed_roles={"assistant"})
    except ValueError as error:
        raise ValueError(f"{location}: {error}") from error
    if record["completion"][-1]["role"] != "assistant":
        raise ValueError(f"{location}: completion must end with an assistant message")


def validate_dpo_record(record: dict[str, Any], location: str = "DPO record") -> None:
    """Validate that every preference pair contains two distinct answers."""

    try:
        validate_messages(record.get("prompt"))
        validate_messages(record.get("chosen"), allowed_roles={"assistant"})
        validate_messages(record.get("rejected"), allowed_roles={"assistant"})
    except ValueError as error:
        raise ValueError(f"{location}: {error}") from error
    if record["chosen"] == record["rejected"]:
        raise ValueError(f"{location}: chosen and rejected answers must differ")


def load_sft_dataset(path: str | Path, limit: int | None = None) -> Dataset:
    """Expose only trainer-relevant SFT fields while retaining message structure."""

    records = load_jsonl(path)
    if limit is not None:
        records = records[:limit]
    for index, record in enumerate(records):
        validate_sft_record(record, f"{path}:{index + 1}")
    return Dataset.from_list(
        [{"prompt": row["prompt"], "completion": row["completion"]} for row in records]
    )


def validate_sft_tokenization(tokenizer: Any, dataset: Any, context_length: int) -> None:
    """Preflight the exact conversational prompt/completion span SFTTrainer masks.

    TRL tokenizes the generation prompt separately, then the complete
    conversation, and derives completion_mask from the prompt token count.
    Mirror that path here so prefix drift or right truncation cannot silently
    remove assistant-turn termination supervision.
    """
    end_id = tokenizer.convert_tokens_to_ids("<|im_end|>")
    unknown = getattr(tokenizer, "unk_token_id", None)
    if end_id is None or end_id == unknown:
        raise ValueError("Tokenizer does not expose Qwen3 <|im_end|>")
    for index, row in enumerate(dataset, 1):
        prompt_result = tokenizer.apply_chat_template(
            row["prompt"], tokenize=True, add_generation_prompt=True,
        )
        full_result = tokenizer.apply_chat_template(
            row["prompt"] + row["completion"], tokenize=True, add_generation_prompt=False,
        )
        prompt_ids = prompt_result["input_ids"] if hasattr(prompt_result, "keys") else prompt_result
        full_ids = full_result["input_ids"] if hasattr(full_result, "keys") else full_result
        if hasattr(prompt_ids, "tolist"):
            prompt_ids = prompt_ids.tolist()
        if hasattr(full_ids, "tolist"):
            full_ids = full_ids.tolist()
        if prompt_ids and isinstance(prompt_ids[0], list):
            prompt_ids = prompt_ids[0]
        if full_ids and isinstance(full_ids[0], list):
            full_ids = full_ids[0]
        prompt_ids = list(prompt_ids)
        full_ids = list(full_ids)
        if full_ids[:len(prompt_ids)] != prompt_ids:
            raise ValueError(f"SFT example {index}: tokenized prompt is not a prefix of prompt+completion")
        if len(full_ids) > context_length:
            raise ValueError(f"SFT example {index}: tokenized prompt+completion would be truncated ({len(full_ids)} > {context_length})")
        if int(end_id) not in full_ids[len(prompt_ids):]:
            raise ValueError(f"SFT example {index}: <|im_end|> is absent from the supervised completion span")


def load_dpo_dataset(path: str | Path, limit: int | None = None) -> Dataset:
    """Expose prompt/chosen/rejected fields in TRL's conversational DPO schema."""

    records = load_jsonl(path)
    if limit is not None:
        records = records[:limit]
    for index, record in enumerate(records):
        validate_dpo_record(record, f"{path}:{index + 1}")
    return Dataset.from_list(
        [
            {"prompt": row["prompt"], "chosen": row["chosen"], "rejected": row["rejected"]}
            for row in records
        ]
    )


def pack_causal_text(tokenizer: Any, text: str, block_size: int) -> Dataset:
    """Pack one token stream into fixed-length next-token training examples.

    Fixed blocks make the causal objective explicit: at every position the
    model predicts the following token.  Remainder tokens are dropped rather
    than padded into a misleading partial training example.
    """

    if block_size < 2:
        raise ValueError("block_size must be at least 2")
    # Calling the high-level tokenizer on an entire corpus emits a misleading
    # model-length warning before we have a chance to pack it.  The backend
    # returns the exact same token IDs without pretending the whole corpus will
    # be one model input.
    if hasattr(tokenizer, "backend_tokenizer"):
        token_ids = tokenizer.backend_tokenizer.encode(text, add_special_tokens=False).ids
    else:
        token_ids = tokenizer(text, add_special_tokens=False)["input_ids"]
    usable = len(token_ids) - (len(token_ids) % block_size)
    blocks = [token_ids[start : start + block_size] for start in range(0, usable, block_size)]
    if not blocks:
        raise ValueError(
            f"Corpus produced fewer than {block_size} tokens; use more data or a smaller block size"
        )
    return Dataset.from_dict(
        {
            "input_ids": blocks,
            "attention_mask": [[1] * block_size for _ in blocks],
        }
    )


def pack_causal_file(
    tokenizer: Any,
    path: str | Path,
    block_size: int,
    *,
    chunk_chars: int = 1_000_000,
    max_blocks: int | None = None,
    cache_dir: str | Path | None = None,
) -> Dataset:
    """Pack a large text file without materializing its whole token stream.

    ``pack_causal_text`` is convenient for small corpora, but a 95M-token base
    corpus can make a Python list of token IDs consume many gigabytes.  This
    generator tokenizes bounded character chunks, carries only the unfinished
    block between chunks, and lets ``datasets`` persist the resulting Arrow
    table on disk.
    """

    source = require_file(path, "prepared text corpus")
    if block_size < 2:
        raise ValueError("block_size must be at least 2")
    if chunk_chars < block_size:
        raise ValueError("chunk_chars must be at least block_size")

    def generate():
        emitted = 0
        carry: list[int] = []
        if hasattr(tokenizer, "backend_tokenizer"):
            encode = lambda value: tokenizer.backend_tokenizer.encode(
                value, add_special_tokens=False
            ).ids
        else:
            encode = lambda value: tokenizer(value, add_special_tokens=False)["input_ids"]
        with source.open(encoding="utf-8") as handle:
            while True:
                chunk = handle.read(chunk_chars)
                if not chunk:
                    break
                ids = carry + list(encode(chunk))
                usable = len(ids) - (len(ids) % block_size)
                for start in range(0, usable, block_size):
                    if max_blocks is not None and emitted >= max_blocks:
                        return
                    block = ids[start : start + block_size]
                    yield {"input_ids": block, "attention_mask": [1] * block_size}
                    emitted += 1
                carry = ids[usable:]

    dataset = Dataset.from_generator(
        generate,
        cache_dir=str(cache_dir) if cache_dir is not None else None,
        fingerprint=hashlib.sha256(source.read_bytes()).hexdigest(),
    )
    if len(dataset) == 0:
        raise ValueError(
            f"Corpus produced fewer than {block_size} tokens; use more data or a smaller block size"
        )
    return dataset


def dump_jsonl(path: str | Path, records: Iterable[dict[str, Any]]) -> None:
    """Write deterministic UTF-8 JSONL for the smoke-data preparation step."""

    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
