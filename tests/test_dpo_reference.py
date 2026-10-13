"""The DPO comparison policy is a genuinely frozen SFT copy."""

from src.posttrain_dpo import load_frozen_reference_model, reference_is_frozen


def test_reference_policy_is_frozen(complete_smoke_root) -> None:
    reference = load_frozen_reference_model(complete_smoke_root / "02_sft")
    assert reference_is_frozen(reference)
    assert sum(parameter.numel() for parameter in reference.parameters() if parameter.requires_grad) == 0
