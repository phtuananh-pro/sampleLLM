"""DPO must never modify the frozen SFT LoRA reference adapter."""
from types import SimpleNamespace
import torch
from src.train import (
    reference_adapter_is_frozen,
    reference_matches_starting_policy,
    make_dpo_config,
    STAGES,
    LEARNING_RATES,
)


def fake_model(trainable=False,include=True):
    class Model:
        def named_parameters(self):
            args = []
            if include:
                args.append(("block.lora_A.ref.weight", SimpleNamespace(
                    requires_grad=trainable, detach=lambda: torch.tensor([1.0])
                )))
            args.append(("block.lora_A.default.weight", SimpleNamespace(
                requires_grad=True, detach=lambda: torch.tensor([1.0])
            )))
            return args
    return Model()


def test_frozen_reference_adapter():
    assert reference_adapter_is_frozen(fake_model()) is True
    assert reference_adapter_is_frozen(fake_model(trainable=True)) is False
    assert reference_adapter_is_frozen(fake_model(include=False)) is False


def test_reference_is_initially_an_exact_copy_of_sft():
    assert reference_matches_starting_policy(fake_model())
    assert not reference_matches_starting_policy(fake_model(include=False))


def test_dpo_config_accepts_pinned_trl_api(tmp_path):
    # Regression: TRL v1.14.1 rejects model_adapter_name/ref_adapter_name.
    config = make_dpo_config({"output_dir": str(tmp_path)}, max_length=512, beta=0.1)
    assert config.max_length == 512
    assert config.beta == 0.1


def test_expected_model_stages():
    assert list(STAGES)==["cpt","sft","dpo"]
    assert LEARNING_RATES["dpo"] < LEARNING_RATES["sft"]
