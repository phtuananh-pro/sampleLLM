"""EOS-delimited pretraining corpus and geography mixing invariants."""
from io import StringIO
import json
from pathlib import Path
import pytest
from scripts.dataset_utils import write_pretraining_document
from scripts.build_base_dataset import build
from scripts.validate_datasets import validate_base
from src.constants import EOS_TOKEN
from src.data import pack_causal_text, validate_eos_tokenizer
from src.train_tokenizer import train_tokenizer


def test_document_writer_emits_one_eos_per_nonempty_document():
    buffer=StringIO()
    assert write_pretraining_document(buffer, " First document. ")
    assert write_pretraining_document(buffer, "Second document." + EOS_TOKEN)
    assert not write_pretraining_document(buffer, " ")
    assert buffer.getvalue().count(EOS_TOKEN)==2


def test_tokenizer_eos_and_packing(tmp_path: Path):
    corpus=tmp_path/"text.txt"
    corpus.write_text(f"Australia is in Oceania.\n{EOS_TOKEN}\n" * 30, encoding="utf-8")
    tokenizer=train_tokenizer(corpus,tmp_path/"tokenizer",vocab_size=128,model_max_length=64)
    validate_eos_tokenizer(tokenizer)
    packed=pack_causal_text(tokenizer,corpus.read_text(encoding="utf-8"),block_size=8)
    assert len(packed)>0


def test_base_validator_rejects_corpus_without_eos(tmp_path: Path):
    base=tmp_path/"base"
    base.mkdir()
    (base/"train.txt").write_text("no boundaries",encoding="utf-8")
    (base/"validation.txt").write_text("no boundaries",encoding="utf-8")
    (base/"dataset_manifest.json").write_text("{}",encoding="utf-8")
    with pytest.raises(ValueError,match="EOS"):
        validate_base(base)


def test_base_builder_mixes_geography_without_changing_source_rows(tmp_path: Path, monkeypatch):
    import scripts.build_base_dataset as builder
    base=tmp_path/"data/base"
    (base/"public").mkdir(parents=True)
    (tmp_path/"geography/source").mkdir(parents=True)
    (tmp_path/"geography/source/countries.jsonl").write_text('{"wikidata_id":"Q408"}\n',encoding="utf-8")
    (base/"public/source_manifest.json").write_text('{"dataset":"FineWeb-Edu"}',encoding="utf-8")
    for name, rows in (
        ("public/fineweb_train.jsonl",[{"text":"English public corpus", "token_count":100}]),
        ("public/fineweb_validation.jsonl",[{"text":"Public validation", "token_count":10}]),
        ("wikipedia_train.jsonl",[{"text":"Canberra is the capital of Australia.", "token_count":30}]),
        ("wikipedia_validation.jsonl",[{"text":"Brazil is in South America.", "token_count":10}]),
    ):
        path=base/name
        path.write_text("".join(json.dumps(row)+"\n" for row in rows),encoding="utf-8")
    (base/"wikipedia_manifest.json").write_text("{}",encoding="utf-8")
    monkeypatch.setattr(builder,"ROOT",tmp_path)
    result=build(base,geography_share=0.2,seed=42)
    assert result["wikipedia_tokens"] == 30
    assert result["wikipedia_repetitions"] == 1
    assert (base/"train.txt").read_text(encoding="utf-8").count(EOS_TOKEN)==2
    assert (base/"validation.txt").read_text(encoding="utf-8").count(EOS_TOKEN)==2
