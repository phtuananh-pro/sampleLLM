"""Regression checks for the Qwen3.5 text configuration."""
from types import SimpleNamespace
from src.model import architecture_metadata, LORA_TARGETS


def test_nested_text_config_is_used_in_manifest():
    text = SimpleNamespace(model_type="qwen3_5_text", vocab_size=248320,
                           hidden_size=2048, max_position_embeddings=262144)
    composite = SimpleNamespace(model_type="qwen3_5", text_config=text)
    assert architecture_metadata(composite) == architecture_metadata(text)
    assert architecture_metadata(composite)["max_position_embeddings"] == 262144


def test_lora_targets_cover_hybrid_attention():
    assert {"q_proj", "k_proj", "v_proj", "o_proj", "in_proj_qkv",
            "in_proj_z", "in_proj_a", "in_proj_b", "out_proj",
            "gate_proj", "up_proj", "down_proj"} <= set(LORA_TARGETS)
