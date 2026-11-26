import torch
from src.debug_embeddings import scan_row, pair_measure


def test_duplicate_row_scan_includes_padding_and_near_duplicates():
    weight = torch.tensor([[1., 0.], [1., 0.], [1., 0.0005], [0., 1.], [1., 0.]])
    report = scan_row(weight, 0, {0, 1, 2, 3}, chunk_size=2)
    assert report["exact_ids"] == [0, 1, 4]
    assert report["exact_valid_count"] == 2
    assert report["exact_softmax_probability_upper_bound"] == 1/3
    assert report["relative_l2_le_0_001_count"] == 4
    assert pair_measure(weight, 0, 1)["exact_equal"]
    assert not pair_measure(weight, 0, 2)["exact_equal"]
