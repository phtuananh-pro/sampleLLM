"""Inference generates tokens while leaving assistant weights unchanged."""

import pytest
import torch

from src.infer import (
    build_chat_turn,
    build_parser,
    format_input,
    generate_reply,
    generate_text,
    load_for_inference,
    prepare_input,
    resolve_inference_mode,
    termination_token_ids,
)


def test_direct_chat_builds_each_turn_from_the_current_user_prompt() -> None:
    first = build_chat_turn("Be concise.", "What is the capital of Australia?")
    second = build_chat_turn("Be concise.", "What is the capital of Brazil?")

    assert first == [
        {"role": "system", "content": "Be concise."},
        {"role": "user", "content": "What is the capital of Australia?"},
    ]
    assert second[-1] == {"role": "user", "content": "What is the capital of Brazil?"}
    assert all(message["content"] != "What is the capital of Australia?" for message in second)


def test_chat_history_is_only_included_when_explicitly_supplied() -> None:
    history = [
        {"role": "user", "content": "What is the capital of Australia?"},
        {"role": "assistant", "content": "A previous answer."},
    ]

    messages = build_chat_turn("Be concise.", "What is the capital of Brazil?", history=history)

    assert [message["role"] for message in messages] == [
        "system",
        "user",
        "assistant",
        "user",
    ]
    assert messages[-1] == {"role": "user", "content": "What is the capital of Brazil?"}
    messages[1]["content"] = "changed copy"
    assert history[0]["content"] == "What is the capital of Australia?"


def test_conversation_history_is_opt_in() -> None:
    parser = build_parser()

    assert parser.parse_args([]).mode == "auto"
    assert parser.parse_args(["--show-context-text"]).show_context_text is True


def test_prepared_input_exposes_the_exact_left_truncated_model_ids() -> None:
    class Model:
        config = type("Config", (), {"max_position_embeddings": 5})()

    class Tokenizer:
        def __call__(self, text, *, return_tensors, add_special_tokens):
            ids = list(range(1, len(text.split()) + 1))
            return {
                "input_ids": torch.tensor([ids]),
                "attention_mask": torch.ones((1, len(ids)), dtype=torch.long),
            }

        def decode(self, ids, *, skip_special_tokens=False):
            return " ".join(str(value) for value in ids)

    prepared = prepare_input(
        Model(),
        Tokenizer(),
        "one two three four five",
        max_new_tokens=2,
    )

    assert prepared.encoded["input_ids"].tolist() == [[3, 4, 5]]
    assert prepared.model_input_text == "3 4 5"
    assert prepared.input_tokens == 3
    assert prepared.was_truncated is True


def test_qwen_assistant_end_turn_is_a_generation_stop_token() -> None:
    class Tokenizer:
        eos_token_id = 2
        unk_token_id = 0
        pad_token_id = 0

        def convert_tokens_to_ids(self, token):
            return {"<|im_end|>": 3}.get(token, 0)

        def __call__(self, text, *, return_tensors, add_special_tokens):
            return {"input_ids": torch.tensor([[8]]), "attention_mask": torch.tensor([[1]])}

        def decode(self, ids, *, skip_special_tokens=False):
            return "Paris."

    class Model(torch.nn.Module):
        def __init__(self):
            super().__init__()
            self.weight = torch.nn.Parameter(torch.zeros(1))
            self.config = type("Config", (), {"max_position_embeddings": 32})()
            self.generation = None

        def generate(self, *, input_ids, **kwargs):
            self.generation = kwargs
            return torch.cat((input_ids, torch.tensor([[9, 3]])), dim=1)

    tokenizer = Tokenizer()
    model = Model()
    answer, stats = generate_text(model, tokenizer, "capital of france", max_new_tokens=20)

    assert termination_token_ids(tokenizer) == [2, 3]
    assert model.generation["eos_token_id"] == [2, 3]
    assert "repetition_penalty" not in model.generation
    assert model.generation["no_repeat_ngram_size"] == 3
    assert answer == "Paris."
    assert stats["ended_with_terminator"] is True
    assert stats["ended_with_im_end"] is True
    assert stats["ending_token_id"] == 3
    assert stats["generated_token_ids"] == [9, 3]


def test_repetition_penalty_is_configurable_and_off_by_default() -> None:
    assert build_parser().parse_args([]).repetition_penalty == 1.0
    assert build_parser().parse_args(["--repetition-penalty", "1.15"]).repetition_penalty == 1.15
    assert build_parser().parse_args([]).no_repeat_ngram_size == 3
    assert build_parser().parse_args(["--no-repeat-ngram-size", "0"]).no_repeat_ngram_size == 0


@pytest.mark.parametrize(
    ("directory", "stage"),
    [("00_pretrained", "pretrained"), ("01_cpt", "cpt"), ("02_sft", "sft"), ("03_dpo", "dpo")],
)
def test_inference_loads_every_learned_stage(complete_smoke_root, directory, stage) -> None:
    model, tokenizer, manifest = load_for_inference(complete_smoke_root / directory, "cpu")
    assert manifest["stage"] == stage
    assert max(tokenizer.get_vocab().values()) < model.config.vocab_size
    assert all(not parameter.requires_grad for parameter in model.parameters())


def test_auto_mode_resolves_from_checkpoint_stage() -> None:
    assert resolve_inference_mode("auto", "pretrained") == "completion"
    assert resolve_inference_mode("auto", "cpt") == "completion"
    assert resolve_inference_mode("auto", "sft") == "chat"
    assert resolve_inference_mode("auto", "dpo") == "chat"
    assert resolve_inference_mode("completion", "dpo") == "completion"
    assert resolve_inference_mode("chat", "pretrained") == "chat"


def test_completion_and_chat_formatting_have_distinct_inputs(complete_smoke_root) -> None:
    base_model, base_tokenizer, _ = load_for_inference(complete_smoke_root / "01_cpt", "cpu")
    del base_model
    sft_model, chat_tokenizer, _ = load_for_inference(complete_smoke_root / "02_sft", "cpu")
    del sft_model
    messages = [{"role": "user", "content": "Paris is the capital of"}]

    raw = format_input(base_tokenizer, messages, "completion")
    chat = format_input(chat_tokenizer, messages, "chat")
    assert raw == "Paris is the capital of"
    assert "<|user|>" not in raw
    assert "<|assistant|>" not in raw
    assert "<|im_start|>user" in chat
    assert "<|im_start|>assistant" in chat


def test_inference_has_no_optimizer_or_weight_update(complete_smoke_root) -> None:
    model, tokenizer, _ = load_for_inference(complete_smoke_root / "03_dpo", "cpu")
    before = {name: tensor.detach().clone() for name, tensor in model.state_dict().items()}
    _, stats = generate_reply(
        model,
        tokenizer,
        [{"role": "user", "content": "What is the capital of Japan?"}],
        max_new_tokens=1,
    )
    assert stats["generated_tokens"] >= 1
    assert all(parameter.grad is None for parameter in model.parameters())
    assert all(torch.equal(before[name], tensor) for name, tensor in model.state_dict().items())
