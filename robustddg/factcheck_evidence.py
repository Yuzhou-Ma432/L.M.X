"""Evidence for checking descriptions beyond the injected column.

Three sources, kept apart:

* prompt - the exact UFD prompt, recovered by replaying exp1 from its LLM cache
  (``CacheOnlyLLM`` never calls an API; a missing entry raises ``CacheMiss``);
* sample - the CSV exp1 profiled (the first 2,000 rows), re-read with pandas;
* portal - the full dataset on NYC Open Data, from a saved snapshot
  (row count, last update and year range of temporal columns).

A claim can then be "in the prompt" or not, and consistent with the sample or
with the full dataset.
"""
from __future__ import annotations

import hashlib
import json
import re
import warnings
from pathlib import Path

import pandas as pd

from .factcheck import column_terms, find_years, mentions, sentences
from .inject_errors import OPS, inject
from .pipeline import run, semantic_for
from .profiler import profile_df

# ------------------------------------------------------------------- replay --


class CacheMiss(RuntimeError):
    pass


class CacheOnlyLLM:
    """Answers from the exp1 cache only, with the key of `llm.OpenAICompatClient`."""

    def __init__(self, cache_dir: str | Path, model: str = "deepseek-chat", temperature: float = 0.0):
        self.dir, self.model, self.temperature = Path(cache_dir), model, temperature
        self.prompts: list[str] = []

    def chat(self, system: str, user: str, max_tokens: int = 400) -> str:
        key = json.dumps([self.model, self.temperature, max_tokens, system, user])
        path = self.dir / f"{hashlib.sha256(key.encode()).hexdigest()}.json"
        if not path.exists():
            raise CacheMiss(f"no cached response for a {max_tokens}-token call")
        self.prompts.append(user)
        return json.loads(path.read_text(encoding="utf-8"))["content"]


def load_corpus(corpus_dir: str | Path, max_rows: int = 2000) -> list[dict]:
    """As `corpus.load`, but reads meta.json as UTF-8 (fails on Chinese Windows otherwise)."""
    d = Path(corpus_dir)
    out = []
    for m in json.loads((d / "meta.json").read_text(encoding="utf-8")):
        f = d / f"{m['id']}.csv"
        if f.exists():
            df = pd.read_csv(f, nrows=max_rows, low_memory=False)
            out.append({**m, "df": df[[c for c in df.columns if not str(c).startswith(":@")]]})
    return out


def _run(llm: CacheOnlyLLM, df, title, **kw) -> dict:
    start = len(llm.prompts)
    res = run(df, title, llm, **kw)                 # calls: topic, UFD, SFD
    return {"ufd": res.ufd, "sfd": res.sfd, "profile_text": res.profile_text,
            "ufd_prompt": llm.prompts[start + 1]}


def replay_dataset(d: dict, llm: CacheOnlyLLM) -> dict:
    """Repeat exp1's runs for one dataset (as experiments/exp1_propagation.main).

    Returns {"clean": run, "ops": {op: {"injection", "corrupt", "corrupt_cc"}}}.
    """
    df, title = d["df"], d["title"]
    prof = profile_df(df, title)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        sem = semantic_for(llm, df)
        out = {"clean": _run(llm, df, title, profile=prof, semantic=sem), "ops": {}}
        for op in OPS:
            inj = inject(prof, op, d["id"])
            if inj is None:
                continue
            bad, rec = inj
            out["ops"][op] = {"injection": rec.dict(),
                              "corrupt": _run(llm, df, title, profile=bad, semantic=sem),
                              "corrupt_cc": _run(llm, df, title, profile=bad, semantic=sem, crosscheck=True)}
    return out


def column_line(profile_text: str, column: str) -> str:
    """The rendered profile line of one column ('**col**: ...')."""
    m = re.search(rf"^\*\*{re.escape(column)}\*\*: .*$", profile_text, re.M)
    return m.group(0) if m else ""


# ------------------------------------------------------------- sample facts --

_YEAR_NAME = re.compile(r"year|yr\b|fy\b", re.I)


def year_range(name: str, s: pd.Series) -> tuple[int, int] | None:
    """Year range of a date column (>=90% parse) or of a year-named integer column."""
    nn = s.dropna().astype(str)
    if len(nn) and nn.str.match(r"^\d{4}-\d{2}-\d{2}|^\d{1,2}/\d{1,2}/\d{2,4}").mean() > 0.9:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            dt = pd.to_datetime(nn, errors="coerce", format="mixed")
        if dt.notna().mean() > 0.9:
            dt = dt.dropna()
            return int(dt.min().year), int(dt.max().year)
    if _YEAR_NAME.search(name):
        v = pd.to_numeric(s, errors="coerce").dropna()
        if len(v) and v.between(1800, 2100).mean() > 0.9 and (v % 1 == 0).all():
            return int(v.min()), int(v.max())
    return None


def sample_facts(df: pd.DataFrame) -> dict:
    """Row count and year range of every temporal column in the sample."""
    temporal = {str(c): list(r) for c in df.columns if (r := year_range(str(c), df[c]))}
    return {"n_rows": len(df), "temporal": temporal}


# ------------------------------------------------------------------- claims --

_ROWWORD = re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+|\d+)\s+((?:[A-Za-z&'-]+\s+){0,4}?)"
                      r"(rows|records|entries|observations)\b", re.I)
_PLURAL = re.compile(r"(?<![\w.,])(\d{1,3}(?:,\d{3})+|\d+)\s+((?:[A-Za-z&'-]+\s+){0,3}?[A-Za-z]+s)\b")
_SAMPLE_WORDS = re.compile(r"\bsampl\w*|\bsubset\b|\bexcerpt\b|\bat least\b|\bfirst \d", re.I)


def row_claims(text: str, sample_n: int) -> list[dict]:
    """Numbers stated as a count of rows/records, or equal to the sample size and
    followed by a plural noun ('2,000 candidates')."""
    out = []
    for i, s in enumerate(sentences(text)):
        qualified = bool(_SAMPLE_WORDS.search(s))
        found = set()
        for m in _ROWWORD.finditer(s):
            found.add(m.start())
            out.append({"sentence": i, "text": s, "snippet": m.group(0),
                        "value": int(m.group(1).replace(",", "")), "qualified": qualified})
        for m in _PLURAL.finditer(s):
            v = int(m.group(1).replace(",", ""))
            if (v == sample_n and m.start() not in found
                    and not re.search(r"distinct|unique|columns?|fields", m.group(0), re.I)):
                out.append({"sentence": i, "text": s, "snippet": m.group(0), "value": v,
                            "qualified": qualified})
    return out


def classify_row_claim(value: int, qualified: bool, sample_n: int, portal_n: int | None,
                       portal_updated: bool = False) -> str:
    """Without a portal count a claim is unverifiable, not wrong. If the portal was
    possibly updated after the sample, a mismatch is reported separately."""
    if portal_n is not None and value == portal_n:
        return "matches_full_dataset"
    if value != sample_n:
        return "other_number"
    if portal_n is None:
        return "unverifiable_full_count"
    if portal_n == sample_n:
        return "matches_full_dataset"
    if qualified:
        return "sample_size_qualified"
    return "sample_size_as_dataset_size_portal_updated" if portal_updated else "sample_size_as_dataset_size"


def year_claims(text: str, prompt: str, sample_years: dict, portal_years: dict | None,
                injected: tuple[str, list[int]] | None = None) -> list[dict]:
    """Every year mention, bound to the temporal columns named in its sentence.

    A bound year must lie inside one of those columns' ranges (overlap is not
    enough). Unbound years are not judged. portal_years None = portal
    unreachable. `injected` = (column, fake years) for a date_range corruption.
    """
    def within(span, r):
        return r is not None and r[0] <= span[0] and span[1] <= r[1]

    out = []
    for i, s in enumerate(sentences(text)):
        bound = [c for c in sample_years if mentions(s, column_terms(c))]
        for _, raw, span in find_years(s):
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
                cat = "bound_not_supported"
            out.append({"sentence": i, "text": s, "year": raw, "span": list(span),
                        "bound_columns": bound, "in_prompt": in_prompt, "category": cat})
    return out
