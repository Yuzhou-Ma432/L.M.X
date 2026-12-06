"""Offline tests for robustddg.factcheck_replay and robustddg.factcheck_level_b (no network, no API)."""
import hashlib
import json

import pandas as pd
import pytest

from robustddg.factcheck_level_b import (classify_row_claim, column_line, recompute_reference, row_claims,
                              sample_facts, year_claims, year_range)
from robustddg.factcheck_replay import CacheMiss, CacheOnlyLLM


def test_cache_only_llm_uses_openai_client_key(tmp_path):
    system, user = "sys", "hello"
    key = json.dumps(["deepseek-chat", 0.0, 400, system, user])     # OpenAICompatClient._key
    (tmp_path / f"{hashlib.sha256(key.encode()).hexdigest()}.json").write_text('{"content": "hi"}')
    llm = CacheOnlyLLM(tmp_path)
    assert llm.chat(system, user) == "hi"
    with pytest.raises(CacheMiss):
        llm.chat(system, "not cached")
    assert [c["hit"] for c in llm.log] == [True, False]


def test_year_range_dates_and_year_columns():
    assert year_range("arrest_date", pd.Series(["2025-12-28T00:00:00.000", "2025-12-31T00:00:00.000"])) == (2025, 2025)
    assert year_range("brth_yr", pd.Series([2020, 2021, 2020])) == (2020, 2021)
    assert year_range("count", pd.Series([2020, 2021])) is None          # not a year-named column
    assert year_range("borough", pd.Series(["BRONX", "QUEENS"])) is None


def test_recompute_reference():
    df = pd.DataFrame({"year": [2007, 2015, 2021], "cnt": ["$2", "47,700", "1,000"]})
    rec = {"column": "year", "true": {"years": [2007, 2021]}}
    assert recompute_reference(rec, df)["agrees"] is True
    rec = {"column": "cnt", "true": {"numbers": [2.0, 47700.0, 16234.0]}}
    assert recompute_reference(rec, df)["agrees"] is True
    rec = {"column": "cnt", "true": {"numbers": [2.0, 47700.0, 999.0]}}
    assert recompute_reference(rec, df)["agrees"] is False


def test_row_claims_and_classes():
    t = "This dataset contains 2,000 NYPD arrest records with 19 columns. It covers 2,000 distinct dates."
    c = row_claims(t, sample_n=2000)
    assert [x["value"] for x in c] == [2000]                     # "distinct dates" is not a row count
    assert classify_row_claim(2000, False, 2000, 350000) == "sample_size_as_dataset_size"
    # dataset possibly updated after the sample: reported separately, not as a confirmed error
    assert classify_row_claim(2000, False, 2000, 350000, portal_updated=True) == \
        "sample_size_as_dataset_size_portal_updated"
    q = row_claims("It holds 2,000 sampled rows and 23 columns.", 2000)
    assert len(q) == 1 and q[0]["qualified"]
    assert classify_row_claim(2000, True, 2000, 350000) == "sample_size_qualified"
    assert classify_row_claim(681, False, 681, 681) == "matches_full_dataset"
    assert classify_row_claim(1600, False, 2000, 350000) == "other_number"
    assert classify_row_claim(2000, False, 2000, None) == "unverifiable_full_count"   # portal unknown != wrong


def _cats(text, prompt, sample, portal, injected=None):
    return {y["year"]: y["category"] for y in year_claims(text, prompt, sample, portal, injected)}


def test_years_are_bound_to_the_named_column():
    sample = {"crash_date": [2026, 2026], "vehicle_year": [2004, 2027]}
    portal = {"crash_date": [2012, 2026], "vehicle_year": [2003, 2027]}
    prompt = "Date range: 2026-11-13 to 2026-11-21."
    assert _cats("Crash dates start in 2026.", prompt, sample, portal) == {"2026": "bound_supported_by_sample"}
    assert _cats("Crash dates go back to 2014.", prompt, sample, portal) == {"2014": "bound_supported_by_full_only"}
    # 2010 fits vehicle_year, but the sentence is about crash dates: not supported
    assert _cats("Crash dates go back to 2010.", prompt, sample, portal) == {"2010": "bound_not_supported"}
    assert _cats("Records from 2010.", prompt, sample, portal) == {"2010": "unbound"}   # no column named


def test_years_need_containment_not_overlap():
    sample = {"arrest_date": [2025, 2025]}
    # "2020s" overlaps 2025 but is not inside 2025-2025 -> not supported
    assert _cats("Arrest dates are in the 2020s.", "", sample, sample) == {"2020s": "bound_not_supported"}


def test_years_portal_unknown_is_unverifiable_not_wrong():
    sample = {"crash_date": [2026, 2026]}
    assert _cats("Crash dates go back to 1999.", "", sample, None) == {"1999": "bound_unverifiable"}
    assert _cats("Crash dates go back to 1999.", "", sample, {}) == {"1999": "bound_unverifiable"}


def test_injected_year_from_prompt():
    c = _cats("Arrest dates are from 1988.", "Date range: 1988-12-28 to 1988-12-31.",
              {"arrest_date": [2025, 2025]}, {}, injected=("arrest_date", [1988]))
    assert c == {"1988": "injected_error_from_prompt"}


def test_sample_facts_and_column_line():
    df = pd.DataFrame({"d": ["2021-03-01", "2026-08-01"], "v": [1, 2]})
    assert sample_facts(df) == {"n_rows": 2, "n_cols": 2, "temporal": {"d": [2021, 2026]}}
    text = "Rows: 2.\n**d**: Data is of type datetime. Date range: 2021-03-01 to 2026-08-01.\n**v**: x"
    assert column_line(text, "d").startswith("**d**: Data is of type datetime")
