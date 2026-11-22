"""Generic SFT and DPO schemas are independent of domain-specific generation."""
import pytest
from src.data import validate_dpo_record, validate_sft_record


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
