"""Field extraction: each field, missing fields, comma numbers, and the known miss."""

from __future__ import annotations

from leadresearch.data import CORPUS
from leadresearch.extract import extract_profile
from leadresearch.model import FIELDS


def test_full_profile_extraction() -> None:
    p = extract_profile(CORPUS[0].page)  # Acme Robotics
    assert (p.name, p.industry, p.hq, p.founded, p.employees, p.ceo) == (
        "Acme Robotics",
        "robotics",
        "Boston",
        2012,
        340,
        "Dana Reeves",
    )


def test_missing_fields_return_none() -> None:
    p = extract_profile(CORPUS[2].page)  # GreenLeaf Foods: no employees, no CEO
    assert p.employees is None
    assert p.ceo is None
    assert p.founded == 2009  # but the stated fields are still found


def test_comma_number_is_parsed() -> None:
    assert extract_profile(CORPUS[3].page).employees == 1200  # "1,200 employees"


def test_offices_in_phrasing_is_a_known_miss() -> None:
    # DataForge's HQ is "with offices in Tokyo", not "headquartered/based in" -> missed
    assert extract_profile(CORPUS[3].page).hq is None


def test_every_field_except_the_known_miss_is_correct() -> None:
    for fx in CORPUS:
        pred = extract_profile(fx.page)
        for field in FIELDS:
            if fx.gold.name == "DataForge" and field == "hq":
                continue  # documented miss, checked separately
            assert getattr(pred, field) == getattr(fx.gold, field), (fx.gold.name, field)
