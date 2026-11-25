from src.eval_geography import lexical_scores, aggregate

def test_lexical_scores():
    assert lexical_scores("Paris!", "Paris")["exact_match"]
    assert lexical_scores("", "Paris")["empty"]
    assert lexical_scores("Paris is lovely", "Paris")["reference_token_recall"] == 1
    assert aggregate([]) == {"count": 0}
    assert aggregate([{"scores": lexical_scores("Paris", "Paris")}])["token_f1"] == 1
