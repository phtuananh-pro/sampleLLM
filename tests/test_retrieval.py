from pathlib import Path

from src.retrieval import DEFAULT_INDEX_DIR, Retriever, definition_target, ensure_index, normalize_query
from src.runtime_core import assess_runtime_sufficiency


def test_heading_chunks_are_deterministic_and_queryable(tmp_path: Path) -> None:
    guide = tmp_path / "guide.md"
    guide.write_text(
        "# Runtime\n\nRetrieval changes request context but does not change learned weights.\n\n"
        "## Checkpoints\n\nA checkpoint stores learned parameters.\n",
        encoding="utf-8",
    )
    first_dir, first_manifest = ensure_index(guide, tmp_path / "index", max_chars=400)
    first_chunks = (first_dir / "chunks.jsonl").read_text(encoding="utf-8")
    second_dir, second_manifest = ensure_index(guide, tmp_path / "index", max_chars=400)
    assert first_dir == second_dir
    assert first_manifest == second_manifest
    assert first_chunks == (second_dir / "chunks.jsonl").read_text(encoding="utf-8")

    result = Retriever(first_dir).retrieve("Does retrieval change weights?", candidate_k=2, top_k=1, max_tokens=120)
    assert result.candidate_count <= 2
    assert result.selected_chunks
    assert "Runtime" in result.selected_chunks[0].heading
    assert result.selected_chunks[0].chunk_id.startswith("guide-")
    assert result.sufficiency_status in {"sufficient", "uncertain"}
    assert result.as_dict()["selected_chunks"][0]["heading_path"]


def test_guide_hash_invalidates_index(tmp_path: Path) -> None:
    guide = tmp_path / "guide.md"
    guide.write_text("# One\n\nFirst version of the guide.\n", encoding="utf-8")
    _, first = ensure_index(guide, tmp_path / "index", max_chars=400)
    guide.write_text("# One\n\nSecond version with new evidence.\n", encoding="utf-8")
    _, second = ensure_index(guide, tmp_path / "index", max_chars=400)
    assert first["guide_sha256"] != second["guide_sha256"]


def test_alias_expansion_and_definition_intent() -> None:
    query = normalize_query("Explain SFT and KV cache")
    assert query.intent == "definition"
    assert "supervised fine-tuning" in query.expanded_terms
    assert "key-value cache" in query.expanded_terms


def test_definition_target_and_heading_match_classes() -> None:
    query = normalize_query("What is Transformer?")
    assert definition_target(query) == "transformer"
    exact = Retriever._heading_matches(
        query,
        {"chapter_title": "", "section_heading": "Transformer"},
    )
    narrower = Retriever._heading_matches(
        query,
        {"chapter_title": "", "section_heading": "Transformer Block Architecture Illustration"},
    )
    assert exact["definition_match_class"] == "exact_definition"
    assert narrower["definition_match_class"] == "strong_related"
    assert narrower["narrower_heading_match"] is True


def test_alias_heading_is_explicit_and_sft_stops_compactly(tmp_path: Path) -> None:
    guide = tmp_path / "guide.md"
    guide.write_text(
        "# Part V: LLMs in Reality\n\n"
        "## 5. Supervised Fine-Tuning\n\n"
        "Supervised fine-tuning adapts a base model with instruction-response examples.\n\n"
        "## 6. Other Post-Training\n\n"
        "Other post-training methods may use preference data.\n",
        encoding="utf-8",
    )
    index, _ = ensure_index(guide, tmp_path / "index", max_chars=400)
    result = Retriever(index).retrieve("Explain SFT?", candidate_k=4, top_k=3, max_tokens=200)
    assert result.selected_chunks[0].section_heading == "5. Supervised Fine-Tuning"
    assert result.selected_chunks[0].definition_match_class == "exact_definition"
    assert result.selected_chunks[0].alias_heading_match is True
    assert len(result.selected_chunks) == 1
    assert any("stopped early" in reason for reason in result.selection_reasons)
    assert result.debug_candidates[0]["alias_heading_match"] is True


def test_redundant_chunks_are_skipped_with_debug_reason(tmp_path: Path) -> None:
    guide = tmp_path / "guide.md"
    repeated = "Retrieval changes request context but does not change learned weights. " * 30
    guide.write_text("# Runtime\n\n" + repeated, encoding="utf-8")
    index, _ = ensure_index(guide, tmp_path / "index", max_chars=220, overlap_chars=40)
    result = Retriever(index).retrieve("Does retrieval change weights?", candidate_k=8, top_k=3, max_tokens=500)
    assert any("redundant with selected evidence" in reason for reason in result.selection_reasons)


def test_runtime_sufficiency_gate_preserves_required_query_behavior() -> None:
    retriever = Retriever(DEFAULT_INDEX_DIR)
    expectations = {
        "What is the weather in Paris?": "insufficient",
        "Who won the latest Formula 1 race?": "insufficient",
        "What is the best GPU to buy today?": "insufficient",
        "What is a KV cache?": "sufficient",
        "If I quantize a checkpoint, did I create a new checkpoint?": "sufficient",
        "How do architecture, model, checkpoint, artifact, and runtime relate?": "sufficient",
    }

    for question, expected in expectations.items():
        retrieval = retriever.retrieve(question, candidate_k=10, top_k=3, max_tokens=420)
        assert assess_runtime_sufficiency(question, retrieval).status == expected
