"""DPO must never modify the frozen SFT LoRA reference adapter."""
from types import SimpleNamespace
from src.train import reference_adapter_is_frozen,STAGES,LEARNING_RATES


def fake_model(trainable=False,include=True):
    class Model:
        def named_parameters(self):
            args = []
            if include:
                args.append(("block.lora_A.reference.weight",SimpleNamespace(requires_grad=trainable)))
            args.append(("block.lora_A.default.weight",SimpleNamespace(requires_grad=True)))
            return args
    return Model()


def test_frozen_reference_adapter():
    assert reference_adapter_is_frozen(fake_model()) is True
    assert reference_adapter_is_frozen(fake_model(trainable=True)) is False
    assert reference_adapter_is_frozen(fake_model(include=False)) is False


def test_expected_model_stages():
    assert list(STAGES)==["cpt","sft","dpo"]
    assert LEARNING_RATES["dpo"] < LEARNING_RATES["sft"]
