import pytest
import torch

from src.train import termination_weighted_causal_loss


def test_termination_weighted_loss_matches_manual_causal_ce_and_scales_only_eot():
    # Position 0 predicts label 1; position 1 predicts EOT=2; positions 2/3
    # predict masked labels and must not enter either numerator or denominator.
    logits = torch.tensor([[[0.0, 2.0, 0.0], [0.0, 0.0, 2.0],
                            [2.0, 0.0, 0.0], [0.0, 2.0, 0.0], [2.0, 0.0, 0.0]]])
    labels = torch.tensor([[-100, 1, 2, -100, -100]])
    per = torch.nn.functional.cross_entropy(
        logits[:, :-1].reshape(-1, 3), labels[:, 1:].reshape(-1),
        ignore_index=-100, reduction="none",
    )
    expected = (per[0] + 4 * per[1]) / 2
    actual = termination_weighted_causal_loss(logits, labels, 2, 4.0)
    assert torch.allclose(actual, expected)


def test_weighted_loss_uses_trainer_global_supervised_count_when_provided():
    logits = torch.zeros(1, 3, 3)
    labels = torch.tensor([[-100, 1, 2]])
    # Both supervised positions have CE=log(3); an accumulation-wide count
    # of four divides the local weighted sum by that shared token count.
    expected = (torch.log(torch.tensor(3.0)) + 3 * torch.log(torch.tensor(3.0))) / 4
    assert torch.allclose(termination_weighted_causal_loss(logits, labels, 2, 3, 4), expected)


def test_weight_one_is_standard_supervised_token_mean():
    logits = torch.tensor([[[0.0, 1.0, 0.0], [1.0, 0.0, 0.0],
                            [0.0, 0.0, 1.0], [0.0, 1.0, 0.0]]])
    labels = torch.tensor([[-100, 1, 2, -100]])
    expected = torch.nn.functional.cross_entropy(
        logits[:, :-1].reshape(-1, 3), labels[:, 1:].reshape(-1), ignore_index=-100,
    )
    assert torch.allclose(termination_weighted_causal_loss(logits, labels, 2, 1.0), expected)


@pytest.mark.parametrize("weight", [0.5, float("nan"), float("inf")])
def test_termination_weight_must_be_finite_and_at_least_one(weight):
    with pytest.raises(ValueError, match="finite and >= 1.0"):
        termination_weighted_causal_loss(torch.zeros(1, 2, 3), torch.tensor([[-100, 1, 2]]), 2, weight)
