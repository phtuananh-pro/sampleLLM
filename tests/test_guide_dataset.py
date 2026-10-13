from scripts.guide_dataset import bundle_fingerprint, load_base, load_eval, load_posttraining, validate_bundle
from scripts.run_pipeline import SEQUENCES


def test_authored_guide_bundle_is_valid_and_read_only() -> None:
    audit = validate_bundle()
    assert audit["guide_version"] == "7.6.3"
    assert load_base().train_count == audit["counts"]["base_train"]
    assert len(load_eval()) == audit["counts"]["eval"]
    assert bundle_fingerprint()


def test_posttraining_sources_are_selected_by_training_schema() -> None:
    sft = load_posttraining("sft")
    dpo = load_posttraining("dpo")
    assert all("completion" in row for row in sft.train)
    assert all({"chosen", "rejected"}.issubset(row) for row in dpo.train)


def test_pipeline_stage_sequences_cover_requested_modes() -> None:
    assert SEQUENCES["all"] == ("base", "sft", "dpo")
    assert SEQUENCES["base+sft"] == ("base", "sft")
    assert SEQUENCES["sft+dpo"] == ("sft", "dpo")
    assert SEQUENCES["base"] == ("base",)
    assert SEQUENCES["sft"] == ("sft",)
    assert SEQUENCES["dpo"] == ("dpo",)
