"""Small CPU checks for read-only diagnostics; no model download."""
import torch
from src.debug_sft import labels_audit, token_score


def test_token_score_rank_and_loss():
    result = token_score(torch.tensor([0.0, 2.0, 1.0]), 2)
    assert result["rank"] == 2
    assert abs(result["probability"] - torch.softmax(torch.tensor([0., 2., 1.]), 0)[2].item()) < 1e-6
    assert result["top"][0]["id"] == 1


def test_actual_labels_detect_wrong_mask_and_shift():
    batch = {"input_ids": torch.tensor([[7, 8, 9]]),
             "labels": torch.tensor([[-100, 8, -100]])}
    result = labels_audit(batch, [7, 8, 9], [-100, 8, 9])
    assert result["input_ids_match"]
    assert not result["labels_match"]
    batch["shift_labels"] = torch.tensor([[8, 9, -100]])
    assert labels_audit(batch, [7, 8, 9], [-100, 8, 9])["shift_labels_match"]
