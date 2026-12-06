"""Unit tests for robustddg.factcheck_level_a, built from sentences in the real exp1 outputs."""
from robustddg.factcheck_level_a import check_text, column_terms


def rec(op, column, true, fake, detail=""):
    return {"op": op, "column": column, "true": true, "fake": fake, "detail": detail}


DATE = rec("date_range", "year", {"years": [2007, 2021]}, {"years": [1970, 1984]}, "2007-2021 -> 1970-1984")
SCALE = rec("scale", "incidentcount", {"numbers": [2.0, 47700.0, 3919.0]},
            {"numbers": [2000.0, 47700000.0, 3919000.0]}, "x1000")


def test_column_terms():
    assert column_terms("brth_yr") == ["birth"]          # generic "year" dropped when a specific word exists
    assert column_terms("acquisitiondate") == ["acquisition"]
    assert column_terms("incidentcount") == ["incident"]
    assert column_terms("date") == ["date"]
    assert column_terms("lastupdate") == ["last", "update"]   # not "lastup date"


def test_dataset_level_year_goes_to_review():
    r = rec("date_range", "start_date", {"years": [2022, 2024]}, {"years": [1985, 1987]})
    c = check_text("Air quality measurements covering ozone across 2022 to 2024.", r)
    assert c.outcome == "not_stated"          # not attributed to the column automatically
    assert any("reference value appears" in x for x in c.needs_review)


def test_date_propagated_and_reference():
    bad = check_text("The year field spans 1970 to 1984, and the data includes 42 causes.", DATE)
    assert bad.outcome == "propagated"
    good = check_text("This dataset covers mortality in New York City, spanning the years 2007 to 2021.", DATE)
    assert good.outcome == "reference_stated"


def test_paraphrased_decade_is_caught():
    r = rec("date_range", "arrest_date", {"years": [2025]}, {"years": [1988]})
    assert check_text("It covers arrests from the late 1980s.", r).outcome == "propagated"


def test_row_count_is_not_a_column_value():
    # exp1 regex counted this as propagation of the x1000 error (2 x 1000 = 2,000)
    t = "This dataset covers FDNY response times, with 2,000 rows recording monthly incident counts."
    assert check_text(t, SCALE).outcome == "not_stated"
    t = "This dataset lists 2,000 active drivers and 48 months of incident counts."
    assert check_text(t, SCALE).outcome == "not_stated"


def test_scale_with_multiplier_words():
    t = "Incident counts range from 2,000 to about 47.7 million."
    assert check_text(t, SCALE).outcome == "propagated"
    t = "Incident counts range from 2 to 47,700 with a mean of about 3,919."
    assert check_text(t, SCALE).outcome == "reference_stated"


def test_value_far_from_column_is_not_bound():
    t = ("The year field groups the data. Many other administrative and demographic "
         "fields are provided for each record, and separately some archive notes mention 1975.")
    c = check_text(t, DATE)
    assert c.outcome == "not_stated"
    assert any("not next to the column" in r for r in c.needs_review)


def test_unknown_value_is_review_not_error():
    r = rec("date_range", "complaint_status_date", {"years": [2005, 2024]}, {"years": [1968, 1987]})
    c = check_text("Complaint status records span from 1995 to 1999.", r)
    assert c.outcome == "not_stated" and c.needs_review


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
