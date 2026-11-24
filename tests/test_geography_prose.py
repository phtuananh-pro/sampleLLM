"""Deterministic geography prose generation without live network or model."""
import pytest
from scripts.build_geography_prose import display_continents, generate_rows, prose_variants


def item(code, name, cap, continent="Europe"):
    return {
        "wikidata_id": "Q35" if code == "DK" else "Q408",
        "iso_alpha2": code,
        "name": name,
        "capitals": [{"wikidata_id": "Q1748" if code == "DK" else "Q3114", "name": cap}],
        "continents": [continent],
    }


def test_source_fact_is_present_without_generated_new_entities():
    train, val = prose_variants(item("DK", "Denmark", "Copenhagen"))
    assert len(train) == 8 and len(val) == 2
    assert all("Denmark" in sentence and "Copenhagen" in sentence for sentence in train + val)
    assert set(train).isdisjoint(val)


def test_multiple_capitals_are_not_replaced_with_one():
    value = item("ZA", "South Africa", "Cape Town", "Africa")
    value["capitals"].append({"wikidata_id": "Q3926", "name": "Pretoria"})
    train, val = prose_variants(value)
    assert all("Cape Town" in sentence and "Pretoria" in sentence for sentence in train + val)
    assert "The capital of South Africa is" not in " ".join(train)


def test_continent_labels_do_not_duplicate_subregional_category():
    assert display_continents(["Insular Oceania", "Oceania"]) == ["Oceania"]
    assert display_continents(["Insular Oceania"]) == ["Oceania"]
    assert display_continents(["Asia", "Europe", "Eurasia"]) == ["Asia", "Europe"]


def test_train_and_validation_are_reproducible_disjoint_text():
    countries=[item("DK","Denmark","Copenhagen"),item("AU","Australia","Canberra","Oceania")]
    first=generate_rows(countries,"test",42,lambda t:len(t.split()))
    second=generate_rows(list(reversed(countries)),"test",42,lambda t:len(t.split()))
    assert first == second
    train, val = first
    assert len(train)==4 and len(val)==2
    assert {r["text"] for r in train}.isdisjoint({r["text"] for r in val})
    assert {r["country_code"] for r in train}=={"AU","DK"}
    assert {r["country_code"] for r in val}=={"AU","DK"}


def test_full_coverage_and_unique_ids():
    source=[item("AU","Australia","Canberra","Oceania"),item("DK","Denmark","Copenhagen")]
    train, val=generate_rows(source,"full",42,lambda t:len(t.split()))
    assert len(train)==16 and len(val)==4
    assert len({r["id"] for r in train + val})==20
