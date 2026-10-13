from io import StringIO
import json
from pathlib import Path

import pytest

from scripts.dataset_utils import write_pretraining_document
from scripts.guide_dataset import GuideSplit
from scripts.validate_datasets import validate_base
from src.constants import EOS_TOKEN
from src.data import pack_causal_text, validate_eos_tokenizer
from src.train_tokenizer import train_tokenizer


def test_document_writer_emits_one_eos_per_nonempty_document() -> None:
    output = StringIO()
    assert write_pretraining_document(output, " First document. ") is True
    assert write_pretraining_document(output, "Second document." + EOS_TOKEN) is True
    assert write_pretraining_document(output, "   ") is False
    assert output.getvalue() == f"First document.\n{EOS_TOKEN}\nSecond document.\n{EOS_TOKEN}\n"
    assert output.getvalue().count(EOS_TOKEN) == 2


def test_literal_eos_is_registered_single_token_and_packing_preserves_it(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus.txt"
    corpus.write_text(f"First document.\n{EOS_TOKEN}\nSecond document.\n{EOS_TOKEN}\n" * 8, encoding="utf-8")
    tokenizer = train_tokenizer(corpus, tmp_path / "tokenizer", vocab_size=128, model_max_length=64)
    validate_eos_tokenizer(tokenizer)
    ids = tokenizer.backend_tokenizer.encode(corpus.read_text(encoding="utf-8"), add_special_tokens=False).ids
    assert ids.count(tokenizer.eos_token_id) == 16
    packed = pack_causal_text(tokenizer, corpus.read_text(encoding="utf-8"), block_size=8)
    packed_ids = [token for row in packed for token in row["input_ids"]]
    assert packed_ids == ids[: len(packed_ids)]
    assert packed_ids.count(tokenizer.eos_token_id) > 0


def test_base_validator_rejects_zero_eos_boundaries(tmp_path: Path) -> None:
    base = tmp_path / "base"
    (base / "public").mkdir(parents=True)
    (base / "train.txt").write_text("legacy corpus without a boundary\n", encoding="utf-8")
    (base / "validation.txt").write_text("legacy validation without a boundary\n", encoding="utf-8")
    (base / "dataset_manifest.json").write_text(
        json.dumps(
            {
                "validation_source": "fineweb-edu-only",
                "fineweb_dataset": "HuggingFaceFW/fineweb-edu",
                "accounting_tokenizer_fingerprint": "fixture",
                "realized_guide_share": 0.05,
            }
        ),
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="contains no explicit EOS"):
        validate_base(base)


def test_base_builder_records_realized_boundary_counts(tmp_path: Path, monkeypatch) -> None:
    import scripts.build_base_dataset as builder

    base = tmp_path / "data" / "base"
    (base / "public").mkdir(parents=True)
    (base / "guide").mkdir()
    (base / "public" / "fineweb_train.jsonl").write_text(
        json.dumps({"text": "FineWeb one", "token_count": 10}) + "\n" + json.dumps({"text": "FineWeb two", "token_count": 10}) + "\n",
        encoding="utf-8",
    )
    (base / "public" / "fineweb_validation.jsonl").write_text(
        json.dumps({"text": "FineWeb validation", "token_count": 10}) + "\n",
        encoding="utf-8",
    )
    (base / "accounting_tokenizer").mkdir()
    (base / "accounting_tokenizer" / "tokenizer.json").write_text("fixture", encoding="utf-8")
    (base / "public" / "source_manifest.json").write_text(
        json.dumps({"dataset": "HuggingFaceFW/fineweb-edu", "revision": "fixture"}),
        encoding="utf-8",
    )
    monkeypatch.setattr(builder, "ROOT", tmp_path)
    guide_path = tmp_path / "guide_train_base.jsonl"
    guide_path.write_text(json.dumps({"id": "guide-1", "text": "Guide chapter", "token_count": 10}) + "\n", encoding="utf-8")
    guide_validation_path = tmp_path / "guide_validation_base.jsonl"
    guide_validation_path.write_text(json.dumps({"id": "guide-val-1", "text": "Guide validation", "token_count": 10}) + "\n", encoding="utf-8")
    monkeypatch.setattr(
        builder,
        "load_base",
        lambda: GuideSplit(
            "base", "base", guide_path, guide_validation_path,
            ({"id": "guide-1", "text": "Guide chapter", "token_count": 10},),
            ({"id": "guide-val-1", "text": "Guide validation", "token_count": 10},),
            {"documents": 2},
        ),
    )
    monkeypatch.setattr(builder, "bundle_fingerprint", lambda: "fixture")
    monkeypatch.setattr("sys.argv", ["build_base_dataset.py", "--profile", "test", "--guide-share", "0.5"])
    builder.main()
    manifest = json.loads((base / "dataset_manifest.json").read_text(encoding="utf-8"))
    assert manifest["document_boundary_token"] == EOS_TOKEN
    assert manifest["train_document_boundaries"] == 4
    assert manifest["validation_document_boundaries"] == 1
    assert (base / "train.txt").read_text(encoding="utf-8").count(EOS_TOKEN) == 4
