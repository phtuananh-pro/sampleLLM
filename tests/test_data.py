"""Generic SFT and DPO schemas are independent of domain-specific generation."""
import pytest
from src.data import (
    pack_causal_file, prepare_sft_tokenized_example, validate_dpo_record,
    validate_sft_record, validate_sft_tokenization,
)
from scripts.validate_datasets import validate_training_format


def prompt(text="What is the capital of Australia?"):
    return [{"role":"user","content":text}]


def test_sft_schema():
    record={"id":"sft-1","prompt":prompt(),"completion":[{"role":"assistant","content":"Canberra."}]}
    validate_sft_record(record)
    with pytest.raises(ValueError,match="unsupported role"):
        validate_sft_record({**record,"completion":[{"role":"user","content":"wrong"}]})


def test_dpo_schema():
    record={"id":"dpo-1","prompt":prompt(),
        "chosen":[{"role":"assistant","content":"Canberra! Sydney gets the fame."}],
        "rejected":[{"role":"assistant","content":"Canberra."}]}
    validate_dpo_record(record)
    with pytest.raises(ValueError,match="differ"):
        validate_dpo_record({**record,"rejected":record["chosen"]})


class TemplateTokenizer:
    eos_token_id = 2
    unk_token_id = 0

    def __init__(self, *, long=False, missing_end=False):
        self.long = long
        self.missing_end = missing_end

    def convert_tokens_to_ids(self, token):
        return 3 if token == "<|im_end|>" else 0

    def apply_chat_template(self, messages, *, tokenize, add_generation_prompt=False, **kwargs):
        if add_generation_prompt:
            ids = [10, 11]
            return {"input_ids": ids} if kwargs.get("return_dict") else ids
        if self.long:
            ids = [10, 11] + [12] * 511 + ([] if self.missing_end else [3])
        else:
            ids = [10, 11, 12] if self.missing_end else [10, 11, 12, 3]
        return {"input_ids": ids} if kwargs.get("return_dict") else ids


def test_sft_and_dpo_termination_is_present_in_supervised_span():
    sft = {"prompt": prompt(), "completion": [{"role": "assistant", "content": "Canberra."}]}
    dpo = {
        "prompt": prompt(),
        "chosen": [{"role": "assistant", "content": "Canberra!"}],
        "rejected": [{"role": "assistant", "content": "Sydney."}],
    }
    validate_training_format("sft", [sft], TemplateTokenizer())
    validate_training_format("dpo", [dpo], TemplateTokenizer())


@pytest.mark.parametrize("tokenizer", [TemplateTokenizer(long=True), TemplateTokenizer(missing_end=True)])
def test_training_rejects_truncated_or_unterminated_completion(tokenizer):
    row = {"prompt": prompt(), "completion": [{"role": "assistant", "content": "Canberra."}]}
    with pytest.raises(ValueError, match="truncated|end-of-turn"):
        validate_training_format("sft", [row], tokenizer)


def test_cpt_packing_has_no_padding_and_content_hash_avoids_stale_cache(tmp_path):
    class TextTokenizer:
        def __call__(self, text, *, add_special_tokens):
            return {"input_ids": [int(value) for value in text.split()]}

    source = tmp_path / "corpus.txt"
    cache = tmp_path / "cache"
    source.write_text("1 2 3 4 5 6", encoding="utf-8")
    first = pack_causal_file(TextTokenizer(), source, 3, cache_dir=cache)
    assert first["input_ids"] == [[1, 2, 3], [4, 5, 6]]
    assert first["attention_mask"] == [[1, 1, 1], [1, 1, 1]]

    source.write_text("7 8 9 1 2 3", encoding="utf-8")
    second = pack_causal_file(TextTokenizer(), source, 3, cache_dir=cache)
    assert second["input_ids"] == [[7, 8, 9], [1, 2, 3]]


def test_sft_training_preflight_checks_supervised_end_and_truncation():
    row = {"prompt": prompt(), "completion": [{"role": "assistant", "content": "Canberra."}]}
    validate_sft_tokenization(TemplateTokenizer(), [row], 8)
    with pytest.raises(ValueError, match="truncated"):
        validate_sft_tokenization(TemplateTokenizer(long=True), [row], 8)
    with pytest.raises(ValueError, match="absent"):
        validate_sft_tokenization(TemplateTokenizer(missing_end=True), [row], 8)


def test_sft_target_locates_assistant_end_after_role_ends_and_trailing_newline():
    class RoleEndTokenizer:
        unk_token_id = 0

        def convert_tokens_to_ids(self, token):
            return 9 if token == "<|im_end|>" else 0

        def apply_chat_template(self, messages, *, tokenize, add_generation_prompt=False, **kwargs):
            prompt_ids = [1, 10, 9, 2, 11, 9, 3]
            full_ids = prompt_ids + [20, 9, 8]  # assistant EOT then template newline
            ids = prompt_ids if add_generation_prompt else full_ids
            return {"input_ids": ids} if kwargs.get("return_dict") else ids

    row = {"prompt": [{"role": "system", "content": "system"}, prompt()[0]],
           "completion": [{"role": "assistant", "content": "answer"}]}
    prepared = prepare_sft_tokenized_example(RoleEndTokenizer(), row, 10)
    assert prepared["assistant_end_position"] == 8
    assert prepared["full_ids"][-1] == 8
    assert prepared["labels"][:7] == [-100] * 7
    assert prepared["labels"][8] == 9


def test_truncation_before_assistant_eot_does_not_match_earlier_role_ends():
    class RoleEndTokenizer:
        unk_token_id = 0

        def convert_tokens_to_ids(self, token):
            return 9 if token == "<|im_end|>" else 0

        def apply_chat_template(self, messages, *, tokenize, add_generation_prompt=False, **kwargs):
            prompt_ids = [1, 10, 9, 2, 11, 9, 3]
            ids = prompt_ids if add_generation_prompt else prompt_ids + [20, 9, 8]
            return {"input_ids": ids} if kwargs.get("return_dict") else ids

    row = {"prompt": [{"role": "system", "content": "system"}, prompt()[0]],
           "completion": [{"role": "assistant", "content": "answer"}]}
    prepared = prepare_sft_tokenized_example(RoleEndTokenizer(), row, 8)
    assert prepared["truncated"] is True
    assert prepared["assistant_end_position"] == 8
    assert 9 in prepared["input_ids"]  # system/user terminators remain
    assert 9 not in prepared["labels"]  # but no assistant terminator target is supervised
