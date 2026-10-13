import pytest

from scripts.build_sft_dataset import build_split, guide_percent, mixture_counts


def rows(prefix: str, count: int, source: str) -> list[dict[str, object]]:
    return [{"id": f"{prefix}-{index}", "source": source, "value": index} for index in range(count)]


def test_guide_percent_parser_and_boundaries() -> None:
    assert guide_percent("100") == 100
    assert guide_percent("0") == 0
    with pytest.raises(Exception):
        guide_percent("101")
    with pytest.raises(Exception):
        guide_percent("not-a-percent")


def test_100_percent_is_exactly_guide_only() -> None:
    assert mixture_counts(50, 1500, 100) == (50, 0)
    selected, guide_count, public_count = build_split(
        rows("guide", 50, "frontier-models-guide"),
        rows("public", 1500, "smol-smoltalk"),
        100,
        42,
        shuffle_seed=44,
    )
    assert len(selected) == 50
    assert guide_count == 50 and public_count == 0
    assert all(row["source"] == "frontier-models-guide" for row in selected)


def test_0_percent_is_exactly_public_only() -> None:
    assert mixture_counts(50, 1500, 0) == (0, 1500)
    selected, guide_count, public_count = build_split(
        rows("guide", 50, "frontier-models-guide"),
        rows("public", 12, "smol-smoltalk"),
        0,
        42,
        shuffle_seed=44,
    )
    assert len(selected) == 12
    assert guide_count == 0 and public_count == 12
    assert all(row["source"] == "smol-smoltalk" for row in selected)


def test_90_percent_is_deterministic_and_approximately_record_based() -> None:
    guide = rows("guide", 50, "frontier-models-guide")
    public = rows("public", 1500, "smol-smoltalk")
    first = build_split(guide, public, 90, 42, shuffle_seed=44)
    second = build_split(guide, public, 90, 42, shuffle_seed=44)
    assert first == second
    selected, guide_count, public_count = first
    assert guide_count == 50 and public_count == 6
    assert len(selected) == 56
    assert abs(guide_count / len(selected) - 0.90) < 0.02
