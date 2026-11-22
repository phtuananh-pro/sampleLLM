"""Source extraction normalization: no network required."""
from scripts.fetch_geography_source import candidate_rows


def item(country, iso, name, capital=None, continent=None):
    row = {
        "country": {"value": f"http://www.wikidata.org/entity/{country}"},
        "iso": {"value": iso}, "countryLabel": {"value": name},
    }
    if capital:
        row["capital"] = {"value": f"http://www.wikidata.org/entity/{capital[0]}"}
        row["capitalLabel"] = {"value": capital[1]}
    if continent:
        row["continentLabel"] = {"value": continent}
    return row


def test_spql_cartesian_duplicates_become_one_country():
    rows = [
        item("Q408", "AU", "Australia", ("Q3114","Canberra"), "Oceania"),
        item("Q408", "AU", "Australia", ("Q3114","Canberra"), "Oceania"),
        item("Q155", "BR", "Brazil", ("Q2844","Brasilia"), "South America"),
    ]
    result = candidate_rows({"results":{"bindings":rows}})
    assert len(result) == 2
    assert result[0]["iso_alpha2"] == "AU"
    assert len(result[0]["capitals"]) == 1
    assert result[1]["iso_alpha2"] == "BR"
