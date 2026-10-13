"""Tokenizer invariants that must hold across the whole learned lineage."""

from pathlib import Path

from transformers import AutoTokenizer

from src.checkpoint_manifest import tokenizer_identity
from src.constants import ROLE_TOKENS, SPECIAL_TOKENS
from src.train_tokenizer import train_tokenizer


def test_special_tokens_save_reload_and_keep_ids(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus.txt"
    corpus.write_text(
        "<|document|> The base checkpoint predicts the next token. <|end_document|>\n" * 20,
        encoding="utf-8",
    )
    output = tmp_path / "tokenizer"
    original = train_tokenizer(corpus, output, vocab_size=128, model_max_length=64)
    reloaded = AutoTokenizer.from_pretrained(output, local_files_only=True)

    for token in SPECIAL_TOKENS:
        token_id = original.convert_tokens_to_ids(token)
        assert token_id != original.unk_token_id or token == original.unk_token
        assert reloaded.convert_tokens_to_ids(token) == token_id
    assert tokenizer_identity(original) == tokenizer_identity(reloaded)


def test_chat_role_tokens_are_single_preserved_tokens(tmp_path: Path) -> None:
    corpus = tmp_path / "corpus.txt"
    corpus.write_text("roles and checkpoints\n" * 20, encoding="utf-8")
    tokenizer = train_tokenizer(corpus, tmp_path / "tokenizer", vocab_size=96)
    for role_token in ROLE_TOKENS.values():
        encoded = tokenizer(role_token, add_special_tokens=False)["input_ids"]
        assert encoded == [tokenizer.convert_tokens_to_ids(role_token)]
    rendered = tokenizer.apply_chat_template(
        [{"role": "user", "content": "What is SFT?"}],
        tokenize=False,
        add_generation_prompt=True,
    )
    assert ROLE_TOKENS["user"] in rendered
    assert ROLE_TOKENS["assistant"] in rendered
