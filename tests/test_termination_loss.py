import pytest
import torch
from collections import defaultdict
from types import SimpleNamespace

from src.train import (
    SFTTrainer, TerminationWeightedSFTTrainer, termination_target_weight_sum,
    termination_weighted_causal_loss,
)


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
    expected = (per[0] + 4 * per[1]) / 5
    actual = termination_weighted_causal_loss(logits, labels, 2, 4.0)
    assert torch.allclose(actual, expected)


def test_weighted_loss_uses_weight_sum_normalization():
    logits = torch.zeros(1, 3, 3)
    labels = torch.tensor([[-100, 1, 2]])
    # Both supervised positions have CE=log(3); total target weight is 1+3.
    expected = torch.log(torch.tensor(3.0))
    assert torch.allclose(termination_weighted_causal_loss(logits, labels, 2, 3), expected)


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


def test_weighted_accumulation_matches_equivalent_combined_variable_length_batch():
    torch.manual_seed(7)
    w, eot = 4.0, 2
    left = torch.randn(1, 3, 4, requires_grad=True)
    right = torch.randn(1, 5, 4, requires_grad=True)
    labels_left = torch.tensor([[-100, 1, eot]])
    labels_right = torch.tensor([[-100, 0, 1, eot, 3]])
    denominator = (
        termination_target_weight_sum(labels_left, eot, w)
        + termination_target_weight_sum(labels_right, eot, w)
    )
    (termination_weighted_causal_loss(left, labels_left, eot, w, denominator)
     + termination_weighted_causal_loss(right, labels_right, eot, w, denominator)).backward()
    accumulated_gradients = (left.grad.clone(), right.grad.clone())

    combined_logits = torch.zeros(2, 5, 4)
    combined_logits[0, :3] = left.detach()[0]
    combined_logits[1, :5] = right.detach()[0]
    combined_logits.requires_grad_()
    combined_labels = torch.full((2, 5), -100, dtype=torch.long)
    combined_labels[0, :3] = labels_left[0]
    combined_labels[1] = labels_right[0]
    termination_weighted_causal_loss(combined_logits, combined_labels, eot, w).backward()
    assert torch.allclose(accumulated_gradients[0][0], combined_logits.grad[0, :3], atol=1e-7)
    assert torch.allclose(accumulated_gradients[1][0], combined_logits.grad[1], atol=1e-7)


def test_weight_one_selects_native_trl_sft_trainer():
    from src.train import sft_trainer_class
    assert sft_trainer_class(1.0) is SFTTrainer
    assert sft_trainer_class(1.01) is TerminationWeightedSFTTrainer


def test_custom_trainer_skips_model_loss_and_keeps_trl_metrics():
    class ToyModel(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.logits = torch.nn.Parameter(torch.tensor([[[0.0, 2.0, 0.0],
                                                            [0.0, 0.0, 2.0],
                                                            [1.0, 0.0, 0.0],
                                                            [0.0, 1.0, 0.0]]]))
            self.forward_keys = None

        def forward(self, **kwargs):
            self.forward_keys = set(kwargs)
            return SimpleNamespace(logits=self.logits)

    trainer = object.__new__(TerminationWeightedSFTTrainer)
    trainer.termination_token_id = 2
    trainer.termination_loss_weight = 3.0
    trainer.accelerator = SimpleNamespace(gather_for_metrics=lambda value: value)
    trainer.args = SimpleNamespace(average_tokens_across_devices=False)
    trainer.aux_loss_enabled = False
    trainer._total_train_tokens = 0
    trainer._tp_size = 1
    trainer._metrics = {"train": defaultdict(list), "eval": defaultdict(list)}
    model = ToyModel()
    labels = torch.tensor([[-100, 1, 2, -100]])
    loss = trainer.compute_loss(model, {
        "input_ids": torch.tensor([[0, 1, 2, 0]]),
        "attention_mask": torch.ones(1, 4, dtype=torch.long), "labels": labels,
    })
    expected = termination_weighted_causal_loss(model.logits, labels, 2, 3.0)
    assert torch.allclose(loss, expected)
    assert "labels" not in model.forward_keys
    assert trainer._metrics["train"]["entropy"] and trainer._metrics["train"]["mean_token_accuracy"]
    assert trainer._metrics["train"]["num_tokens"] == [4]
