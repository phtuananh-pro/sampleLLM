from src.eval_termination import assistant_end_target_state, teacher_forcing_prefix
from trl.trainer.sft_trainer import DataCollatorForLanguageModeling


def test_teacher_forcing_prefix_uses_logits_before_target_not_final_serialized_token():
    # Assistant <|im_end|> is followed by a template newline. Its probability
    # comes from the logit after token 20, not from the final newline position.
    full_ids = [1, 9, 3, 20, 9, 8]
    target_position = 4
    assert teacher_forcing_prefix(full_ids, target_position) == [1, 9, 3, 20]


def test_teacher_forcing_prefix_rejects_absent_or_unpredictable_positions():
    assert teacher_forcing_prefix([1, 2, 3], 0) is None
    assert teacher_forcing_prefix([1, 2, 3], 3) is None


def test_trl_sft_collator_preserves_prompt_mask_and_masks_padding():
    collator = DataCollatorForLanguageModeling(pad_token_id=0)
    batch = collator([
        {"input_ids": [1, 2, 3], "labels": [-100, -100, 3]},
        {"input_ids": [4, 5], "labels": [-100, 5]},
    ])
    assert batch["labels"].tolist() == [[-100, -100, 3], [-100, 5, -100]]


def test_assistant_target_states_are_distinct():
    supervised = {"assistant_end_position": 3, "input_ids": [1, 2, 4, 9],
                  "labels": [-100, -100, 4, 9], "assistant_end_id": 9}
    assert assistant_end_target_state(supervised) == "supervised"
    masked = {**supervised, "labels": [-100, -100, 4, -100]}
    assert assistant_end_target_state(masked) == "masked"
    truncated = {**supervised, "assistant_end_position": 4, "input_ids": [1, 2, 4, 9]}
    assert assistant_end_target_state(truncated) == "truncated"
    missing = {**supervised, "assistant_end_position": None}
    assert assistant_end_target_state(missing) == "missing"
