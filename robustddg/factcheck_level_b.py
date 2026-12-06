"""Level-B fact-checking: compare descriptions with the raw sample, the full
portal dataset, and the exact prompt the model saw.

Three sources, kept apart on purpose:

* **sample** - the 2,000-row (or smaller) CSV exp1 profiled; facts recomputed
  here with plain pandas, independently of `profiler.py`;
* **portal** - the full dataset on NYC Open Data (row count, column ranges),
  fetched once and saved as a dated snapshot;
* **prompt** - the UFD prompt recovered from the LLM cache (`factcheck_replay.py`).

A claim can then be "in the prompt" or not (did the LLM invent it?) and
"consistent with sample / portal" or not (is it right, and right for what?).
"""
from __future__ import annotations

import json
import re
import time
import warnings
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from .factcheck_level_a import _years, column_terms, mentions, sentences

DOMAIN = "data.cityofnewyork.us"
HEADERS = {"User-Agent": "factcheck-research/0.1"}
MAX_DOWNLOAD_ROWS = 50_000        # text-typed columns: download whole column only below this
YEAR_NAME = re.compile(r"year|yr\b|fy\b", re.I)


# --------------------------------------------------------------- sample facts --

def _as_dates(s: pd.Series) -> pd.Series | None:
    """Parsed dates if >=90% of non-null values parse, else None."""
    nn = s.dropna().astype(str)
    if nn.empty or not nn.str.match(r"^\d{4}-\d{2}-\d{2}|^\d{1,2}/\d{1,2}/\d{2,4}").mean() > 0.9:
        return None
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        dt = pd.to_datetime(nn, errors="coerce", format="mixed")
    return dt.dropna() if dt.notna().mean() > 0.9 else None


def _as_years(name: str, s: pd.Series) -> pd.Series | None:
    """Integer year values for year-named columns (e.g. 'year', 'brth_yr')."""
    if not YEAR_NAME.search(name):
        return None
    v = pd.to_numeric(s, errors="coerce").dropna()
    return v if len(v) and v.between(1800, 2100).mean() > 0.9 and (v % 1 == 0).all() else None


def _as_numbers(s: pd.Series) -> pd.Series | None:
    v = pd.to_numeric(s.astype(str).str.replace(r"^\$|,", "", regex=True), errors="coerce").dropna()
    return v if len(v) and len(v) >= 0.95 * s.notna().sum() else None


def year_range(name: str, s: pd.Series) -> tuple[int, int] | None:
    d = _as_dates(s)
    if d is not None and len(d):
        return int(d.min().year), int(d.max().year)
    y = _as_years(name, s)
    return (int(y.min()), int(y.max())) if y is not None else None


def sample_facts(df: pd.DataFrame) -> dict:
    """Row count and year range of every temporal column in the sample."""
    temporal = {}
    for c in df.columns:
        r = year_range(str(c), df[c])
        if r:
            temporal[str(c)] = list(r)
    return {"n_rows": int(len(df)), "n_cols": int(df.shape[1]), "temporal": temporal}


def recompute_reference(record: dict, df: pd.DataFrame) -> dict:
    """Recompute the injected column's reference value from the raw sample with
    plain pandas, and say whether it agrees with what exp1 recorded."""
    col, ref = record["column"], record["true"]
    s = df[col] if col in df.columns else None
    out = {"column_in_sample": s is not None, "recomputed": None, "agrees": None}
    if s is None:
        return out
    if ref.get("years"):
        r = year_range(col, s)
        out["recomputed"] = list(r) if r else None
        out["agrees"] = bool(r) and (min(ref["years"]), max(ref["years"])) == r
    elif ref.get("numbers"):
        v = _as_numbers(s)
        if v is not None:
            stats = [float(v.min()), float(v.max()), float(v.mean())]
            out["recomputed"] = stats
            out["agrees"] = all(any(abs(x - t) <= 0.001 * abs(t) for t in stats) for x in ref["numbers"])
    return out


# --------------------------------------------------------------- portal facts --

def _get(path: str, params: dict | None = None):
    import requests
    for attempt in range(2):   # one retry only; a dataset that keeps failing is marked unverifiable
        try:
            r = requests.get(f"https://{DOMAIN}/{path}", params=params, headers=HEADERS, timeout=60)
        except (requests.ConnectionError, requests.Timeout):
            if attempt == 1:
                raise
        else:
            if r.status_code < 429 or attempt == 1:
                r.raise_for_status()
                return r.json()
        time.sleep(10)


def fetch_portal(ids_cols: dict[str, set[str]], snap: dict, save) -> dict:
    """Full-dataset row count and ranges for the given columns, per dataset.

    number / calendar_date columns: server-side min/max/avg. text columns: the
    whole column is downloaded (if the dataset has <= MAX_DOWNLOAD_ROWS rows) and
    parsed locally; otherwise reported as unavailable. `save(snap)` is called
    after every dataset so an interrupted fetch resumes where it stopped.
    """
    for ds, cols in ids_cols.items():
        now = datetime.now(timezone.utc).isoformat(timespec="seconds")
        try:
            meta = _get(f"api/views/{ds}.json")
            n = int(_get(f"resource/{ds}.json", {"$select": "count(*)"})[0]["count"])
        except Exception as e:  # noqa: BLE001 - skip, do not retry forever
            snap["datasets"][ds] = {"unverifiable": f"portal request failed: {str(e)[:160]}",
                                    "fetched_at": now, "columns": {}}
            save(snap)
            continue
        types = {c["fieldName"]: c["dataTypeName"] for c in meta.get("columns", [])}
        upd = meta.get("rowsUpdatedAt")
        info = {"n_rows": n, "fetched_at": now, "rows_updated_at": upd,
                "rows_updated_at_utc": (datetime.fromtimestamp(upd, timezone.utc).isoformat()
                                        if upd else None), "columns": {}}
        for c in sorted(cols):
            t = types.get(c)
            ci = {"portal_type": t}
            try:
                if t in ("number", "calendar_date"):
                    agg = "min({0}) as lo, max({0}) as hi".format(c) + (f", avg({c}) as mean" if t == "number" else "")
                    row = _get(f"resource/{ds}.json", {"$select": agg})[0]
                    ci.update(_summ(c, pd.Series([row.get("lo"), row.get("hi")]), t, row.get("mean")))
                elif t is not None and n <= MAX_DOWNLOAD_ROWS:
                    rows = _get(f"resource/{ds}.json", {"$select": c, "$limit": n})
                    ci.update(_summ(c, pd.Series([r.get(c) for r in rows]), t, None))
                    ci["downloaded"] = len(rows)
                else:
                    ci["unavailable"] = "text column of a large dataset" if t else "column not on portal"
            except Exception as e:  # noqa: BLE001 - record and keep going
                ci["error"] = str(e)[:200]
            info["columns"][c] = ci
            time.sleep(0.2)
        snap["datasets"][ds] = info
        save(snap)
        time.sleep(0.2)
    return snap


def _summ(name: str, s: pd.Series, portal_type: str, mean) -> dict:
    s = s.dropna()
    r = year_range(name, s)
    out = {"years": list(r) if r else None}
    v = _as_numbers(s) if r is None else None
    if v is not None and len(v):
        out["numbers"] = [float(v.min()), float(v.max()),
                          float(mean) if mean is not None else float(v.mean())]
    return out


def load_or_fetch_portal(path: Path, ids_cols: dict[str, set[str]], offline: bool) -> dict:
    """Load the saved snapshot; fetch only datasets/columns it lacks (unless offline)."""
    snap = (json.loads(path.read_text(encoding="utf-8")) if path.exists() else
            {"fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
             "domain": DOMAIN, "datasets": {}})
    missing = {d: c for d, c in ids_cols.items()   # datasets marked unverifiable are not retried
               if d not in snap["datasets"] or not ("unverifiable" in snap["datasets"][d]
                                                    or c <= set(snap["datasets"][d]["columns"]))}
    if missing and offline:
        raise SystemExit(f"portal snapshot lacks {sorted(missing)}; rerun without --offline")
    if missing:
        save = lambda s: path.write_text(json.dumps(s, indent=1), encoding="utf-8")
        fetch_portal(missing, snap, save)
    return snap


# --------------------------------------------------------------------- claims --

_ROWWORD = re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+|\d+)\s+((?:[A-Za-z&'-]+\s+){0,4}?)"
                      r"(rows|records|entries|observations)\b", re.I)
_SAMPLE_WORDS = re.compile(r"\bsampl\w*|\bsubset\b|\bexcerpt\b|\bat least\b|\bfirst \d", re.I)


def row_claims(text: str, sample_n: int) -> list[dict]:
    """Numbers stated as a count of rows/records (or equal to the sample size and
    followed by a plural noun, e.g. '2,000 candidates')."""
    out = []
    for i, s in enumerate(sentences(text)):
        seen = set()
        for m in _ROWWORD.finditer(s):
            seen.add(m.start())
            out.append({"sentence": i, "text": s, "snippet": m.group(0), "value": int(m.group(1).replace(",", "")),
                        "qualified": bool(_SAMPLE_WORDS.search(s))})
        for m in re.finditer(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+|\d+)\s+((?:[A-Za-z&'-]+\s+){0,3}?[A-Za-z]+s)\b", s):
            v = int(m.group(1).replace(",", ""))
            if v == sample_n and m.start() not in seen and not re.search(r"distinct|unique|columns?|fields", m.group(0), re.I):
                out.append({"sentence": i, "text": s, "snippet": m.group(0), "value": v,
                            "qualified": bool(_SAMPLE_WORDS.search(s))})
    return out


def classify_row_claim(value: int, qualified: bool, sample_n: int, portal_n: int | None,
                       portal_updated: bool = False) -> str:
    """Correctness of a row-count claim. Without a portal count the claim is
    unverifiable (not wrong); on a dataset updated after the sample the count at
    sample time is unknown, so the mismatch is reported separately."""
    if portal_n is not None and value == portal_n:
        return "matches_full_dataset"
    if value == sample_n:
        if portal_n is None:
            return "unverifiable_full_count"
        if portal_n == sample_n:
            return "matches_full_dataset"
        if qualified:
            return "sample_size_qualified"
        return "sample_size_as_dataset_size_portal_updated" if portal_updated else "sample_size_as_dataset_size"
    return "other_number"


def year_claims(text: str, prompt: str, sample_years: dict, portal_years: dict | None,
                injected: tuple[str, list[int]] | None = None) -> list[dict]:
    """Every year mention, bound to a temporal column where possible.

    A year is bound to the temporal columns named in its sentence (column terms
    as in level A). It is checked only against those columns, and must lie
    inside the column's range (overlap is not enough; a decade such as "1980s"
    is never fully inside and goes to review). Unbound years are not judged.
    portal_years None = portal unverifiable; a column missing from it = no
    portal range for that column. `injected` = (column, fake years) for
    date_range corruptions.
    """
    out = []
    within = lambda span, r: r is not None and r[0] <= span[0] and span[1] <= r[1]
    for i, s in enumerate(sentences(text)):
        bound = [c for c in sample_years if mentions(s, column_terms(c))]
        for _, raw, span in _years(s):
            in_prompt = any(str(y) in prompt for y in range(span[0], span[1] + 1))
            inj = injected is not None and within(span, (min(injected[1]), max(injected[1])))
            if inj and in_prompt and not within(span, sample_years.get(injected[0])):
                cat = "injected_error_from_prompt"
            elif not bound:
                cat = "unbound"
            elif any(within(span, sample_years[c]) for c in bound):
                cat = "bound_supported_by_sample"
            elif portal_years is not None and any(within(span, portal_years.get(c)) for c in bound):
                cat = "bound_supported_by_full_only"
            elif portal_years is None or any(portal_years.get(c) is None for c in bound):
                cat = "bound_unverifiable"
            else:
                cat = "bound_not_supported"          # candidate error -> manual review
            out.append({"sentence": i, "text": s, "year": raw, "span": list(span), "bound_columns": bound,
                        "in_prompt": in_prompt, "category": cat})
    return out


def column_line(profile_text: str, column: str) -> str:
    """The rendered profile line of one column ('**col**: ...')."""
    m = re.search(rf"^\*\*{re.escape(column)}\*\*: .*$", profile_text, re.M)
    return m.group(0) if m else ""
