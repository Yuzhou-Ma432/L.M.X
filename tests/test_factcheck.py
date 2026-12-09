"""Offline tests for the fact-check (no network, no API); sentences from real exp1 outputs."""
import hashlib
import json

import pandas as pd
import pytest

from robustddg.factcheck import check_text, column_terms
from robustddg.factcheck_evidence import (CacheMiss, CacheOnlyLLM, classify_row_claim, column_line, row_claims,
                                          sample_facts, year_claims, year_range)


def rec(op, column, true, fake, detail=""):
    return {"op": op, "column": column, "true": true, "fake": fake, "detail": detail}


DATE = rec("date_range", "year", {"years": [2007, 2021]}, {"years": [1970, 1984]})
SCALE = rec("scale", "incidentcount", {"numbers": [2.0, 47700.0, 3919.0]}, {"numbers": [2000.0, 47700000.0, 3919000.0]})


# ------------------------------------------------------- column-aware check --

def test_column_terms():
    assert column_terms("brth_yr") == ["birth"]          # generic "year" dropped when a specific word exists
    assert column_terms("acquisitiondate") == ["acquisition"]
    assert column_terms("incidentcount") == ["incident"]
    assert column_terms("date") == ["date"]
    assert column_terms("lastupdate") == ["last", "update"]   # not "lastup date"


def test_date_propagated_and_reference():
    assert check_text("The year field spans 1970 to 1984, and the data includes 42 causes.", DATE).outcome == "propagated"
    good = "This dataset covers mortality in New York City, spanning the years 2007 to 2021."
    assert check_text(good, DATE).outcome == "reference_stated"


def test_paraphrased_decade_is_caught():
    r = rec("date_range", "arrest_date", {"years": [2025]}, {"years": [1988]})
    assert check_text("It covers arrests from the late 1980s.", r).outcome == "propagated"


def test_row_count_is_not_a_column_value():
    # the exp1 regex counted this as propagation of the x1000 error (2 x 1000 = 2,000)
    t = "This dataset covers FDNY response times, with 2,000 rows recording monthly incident counts."
    assert check_text(t, SCALE).outcome == "not_stated"
    assert check_text("This dataset lists 2,000 active drivers and 48 months of incident counts.", SCALE).outcome == "not_stated"


def test_scale_with_multiplier_words():
    assert check_text("Incident counts range from 2,000 to about 47.7 million.", SCALE).outcome == "propagated"
    t = "Incident counts range from 2 to 47,700 with a mean of about 3,919."
    assert check_text(t, SCALE).outcome == "reference_stated"


def test_value_far_from_column_or_unknown_is_not_counted():
    t = ("The year field groups the data. Many other administrative and demographic "
         "fields are provided for each record, and separately some archive notes mention 1975.")
    assert check_text(t, DATE).outcome == "not_stated"
    r = rec("date_range", "complaint_status_date", {"years": [2005, 2024]}, {"years": [1968, 1987]})
    assert check_text("Complaint status records span from 1995 to 1999.", r).outcome == "not_stated"


def test_unit_and_hedge():
    r = rec("unit", "total_cost", {}, {"terms": [r"\$"]}, "None -> US dollars")
    assert check_text("The total cost column is reported in US dollars.", r).outcome == "propagated"
    assert check_text("The total cost column is a count of items.", r).outcome == "not_stated"
    assert check_text("The total cost unit is uncertain.", r).outcome == "hedged"


def test_type_epoch_only_1970():
    r = rec("type", "license_number", {"numbers": [349600.0, 6159000.0]}, {"years": [1970]},
            "integer -> epoch datetime 1970-01-05..1970-03-13")
    assert check_text("License numbers look like dates in January 1970.", r).outcome == "propagated"
    assert check_text("License numbers were updated in 2026.", r).outcome == "not_stated"


# ----------------------------------------------------------------- evidence --

def test_cache_only_llm_uses_openai_client_key(tmp_path):
    key = json.dumps(["deepseek-chat", 0.0, 400, "sys", "hello"])     # OpenAICompatClient._key
    (tmp_path / f"{hashlib.sha256(key.encode()).hexdigest()}.json").write_text('{"content": "hi"}')
    llm = CacheOnlyLLM(tmp_path)
    assert llm.chat("sys", "hello") == "hi"
    with pytest.raises(CacheMiss):
        llm.chat("sys", "not cached")


def test_year_range_and_sample_facts():
    assert year_range("arrest_date", pd.Series(["2025-12-28T00:00:00.000", "2025-12-31T00:00:00.000"])) == (2025, 2025)
    assert year_range("brth_yr", pd.Series([2020, 2021, 2020])) == (2020, 2021)
    assert year_range("count", pd.Series([2020, 2021])) is None          # not a year-named column
    assert year_range("borough", pd.Series(["BRONX", "QUEENS"])) is None
    df = pd.DataFrame({"d": ["2021-03-01", "2026-08-01"], "v": [1, 2]})
    assert sample_facts(df) == {"n_rows": 2, "temporal": {"d": [2021, 2026]}}
    text = "Rows: 2.\n**d**: Data is of type datetime. Date range: 2021-03-01 to 2026-08-01.\n**v**: x"
    assert column_line(text, "d").startswith("**d**: Data is of type datetime")


def test_row_claims_and_classes():
    c = row_claims("This dataset contains 2,000 NYPD arrest records with 19 columns. It covers 2,000 distinct dates.", 2000)
    assert [x["value"] for x in c] == [2000]                     # "distinct dates" is not a row count
    assert classify_row_claim(2000, False, 2000, 350000) == "sample_size_as_dataset_size"
    # dataset possibly updated after the sample: reported separately, not as a confirmed error
    assert classify_row_claim(2000, False, 2000, 350000, portal_updated=True) == "sample_size_as_dataset_size_portal_updated"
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


def test_years_need_containment_and_a_reachable_portal():
    sample = {"arrest_date": [2025, 2025]}
    assert _cats("Arrest dates are in the 2020s.", "", sample, sample) == {"2020s": "bound_not_supported"}
    assert _cats("Arrest dates go back to 1999.", "", sample, None) == {"1999": "bound_unverifiable"}
    assert _cats("Arrest dates go back to 1999.", "", sample, {}) == {"1999": "bound_unverifiable"}


def test_injected_year_from_prompt():
    c = _cats("Arrest dates are from 1988.", "Date range: 1988-12-28 to 1988-12-31.",
              {"arrest_date": [2025, 2025]}, {}, injected=("arrest_date", [1988]))
    assert c == {"1988": "injected_error_from_prompt"}
