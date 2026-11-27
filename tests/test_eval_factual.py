import pytest

from src.eval_factual import fact_key, summarize, validate_records


def example(fact, question):
    return {"country_code": "FR", "fact_id": fact,
            "prompt": [{"role": "user", "content": question}],
            "completion": [{"role": "assistant", "content": "France"}]}


def test_fact_group_overlap_is_not_prompt_leakage():
    train = [example("fact1", "A?")]
    val = [example("fact1", "B?"), example("fact2", "C?")]
    assert validate_records(train, val) == {"FR:fact1"}
    assert fact_key(val[1]) == "FR:fact2"
    with pytest.raises(ValueError, match="Identical prompt"):
        validate_records(train, [example("fact2", "A?")])


def test_token_weighted_summary():
    common = {"eot_probability": 0.9, "eot_top1": True, "natural_eot": True,
              "other_stop": False, "exhausted": False,
              "lexical": {"exact_match": False, "token_f1": 0.5}}
    a = {**common, "reference_tokens": 2, "reference_nll_sum": 4.0,
         "reference_top1_correct": 1}
    b = {**common, "reference_tokens": 6, "reference_nll_sum": 6.0,
         "reference_top1_correct": 5}
    result = summarize([a, b])
    assert result["reference_mean_nll"] == 1.25
    assert result["reference_top1_accuracy"] == 0.75
    assert result["natural_eot_rate"] == 1.0
