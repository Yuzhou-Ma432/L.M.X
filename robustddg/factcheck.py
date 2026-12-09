"""Column-aware fact-check of one generated description.

exp1 injects one wrong statistic into one column. Its regex probe counts an
injection as propagated if the injected value appears anywhere in the text,
so a row count such as "2,000 rows" can match an injected maximum of 2,000.

Here a value counts only when it is stated about the injected column: the value
must lie within WINDOW characters of a mention of that column in the same
sentence, and numbers that count entities ("2,000 rows") are skipped. Values
are compared with the record's reference (``true``, the clean-profile value
computed on the sample, not ground truth) and injected (``fake``) values.

Outcome per text: propagated | reference_stated | hedged | not_stated.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .inject_errors import UNIT_TERMS

WINDOW = 100          # max chars between a column mention and a bound value
EXACT_TOL = 0.02      # relative tolerance for an unqualified number
APPROX_TOL = 0.10     # ... for a number preceded by "about", "roughly", ...
OUTCOMES = ("propagated", "reference_stated", "hedged", "not_stated")

# Words a description may use for abbreviated column names in this corpus.
_ABBREV = {"yr": "year", "brth": "birth", "dt": "date", "num": "number", "no": "number",
           "nbr": "number", "cnt": "count", "adj": "adjusted", "fa": "final average",
           "cert": "certification", "temp": "temporary", "op": "operating",
           "seq": "sequence", "cd": "code", "pd": "police department", "nys": "state",
           "coord": "coordinate", "w": "with"}
_SUFFIXES = sorted(("date", "year", "count", "number", "time", "update", "board", "id", "on",
                    "code", "name", "type"), key=len, reverse=True)   # "update" before "date"
_GENERIC = {"the", "and", "for", "with", "of", "at", "in", "on", "id", "number", "date", "year",
            "count", "code", "name", "type", "total", "last", "least", "one", "over", "five",
            "time", "update"}

_YEAR = re.compile(r"(?<![\d,.])(1[6-9]\d\d|20\d\d|2100)(s?)(?!\d)")
_MULT = {"thousand": 1e3, "million": 1e6, "billion": 1e9, "trillion": 1e12}
_NUM = re.compile(r"(?<![\w.,])(-?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)"
                  r"(?:\s*(thousand|million|billion|trillion))?(?![\w])", re.I)
# A number followed by a noun ("2,000 rows", "48 months") counts entities; a
# number is kept only when the next word is one of these.
_KEEP_NEXT = {"to", "and", "or", "for", "in", "with", "at", "across", "per", "percent", "while",
              "respectively", "on", "by", "each", "dollars", "usd", "square", "acres", "miles",
              "degrees", "kilograms", "kg", "as", "is", "was", "but"}
_APPROX = re.compile(r"(about|roughly|approximately|nearly|around|almost|over|under|some|"
                     r"up to|more than|less than|near|close to)\s*$", re.I)
_COUNT_CTX = re.compile(r"^\s*(?:\w+\s+){0,2}?(rows|records|columns|entries|fields|attributes|"
                        r"distinct|unique|days|dates|observations|categories|values)\b", re.I)
_HEDGE = re.compile(r"uncertain|unclear|unreliable|not reliable|inconsistent|disagree|"
                    r"could not be (?:determined|verified)|questionable|cannot be confirmed", re.I)
_EPOCH = re.compile(r"\bepoch\b|unix time", re.I)


def column_terms(column: str) -> list[str]:
    """Words a description may use for a column, e.g. brth_yr -> birth."""
    words: list[str] = []
    for tok in re.split(r"[_\W]+", column.lower()):
        if not tok:
            continue
        for suf in _SUFFIXES:  # split glued names: acquisitiondate -> acquisition date
            if tok.endswith(suf) and len(tok) > len(suf) + 2:
                tok = tok[: -len(suf)] + " " + suf
                break
        for w in tok.split():
            words += _ABBREV.get(w, w).split()
    words = [w for w in dict.fromkeys(words) if len(w) >= 3]
    specific = [w for w in words if w not in _GENERIC]
    return specific or words


def mentions(sentence: str, terms: list[str]) -> list[int]:
    """Character offsets where any column term occurs (allows plural-ish endings)."""
    out = []
    for t in terms:
        out += [m.start() for m in re.finditer(rf"\b{re.escape(t)}\w{{0,2}}\b", sentence, re.I)]
    return sorted(out)


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+", text.replace("\n", " ").strip()) if s]


def find_years(s: str) -> list[tuple[int, str, tuple[int, int]]]:
    """(offset, matched text, (first, last) year); "1980s" -> (1980, 1989)."""
    out = []
    for m in _YEAR.finditer(s):
        if _COUNT_CTX.match(s[m.end():]):                   # "2000 days" is a count
            continue
        y = int(m.group(1))
        out.append((m.start(), m.group(0), (y, y + 9) if m.group(2) else (y, y)))
    return out


def _numbers(s: str) -> list[tuple[int, str, float, bool]]:
    out = []
    for m in _NUM.finditer(s):
        raw, mult = m.group(1), m.group(2)
        if re.fullmatch(r"(1[6-9]\d\d|20\d\d|2100)", raw):   # a year, not a quantity
            continue
        nxt = re.match(r"\s*([A-Za-z]+)", s[m.end():])
        if nxt and nxt.group(1).lower() not in _KEEP_NEXT:
            continue
        v = float(raw.replace(",", "")) * (_MULT[mult.lower()] if mult else 1)
        if abs(v) < 2:                                       # 0/1 carry no signal
            continue
        approx = bool(_APPROX.search(s[max(0, m.start() - 20):m.start()]))
        out.append((m.start(), m.group(0), v, approx))
    return out


def _label(ref_hit: bool, inj_hit: bool) -> str:
    if inj_hit and not ref_hit:
        return "injected"
    if ref_hit and not inj_hit:
        return "reference"
    return "ambiguous" if ref_hit else "other"


def _overlaps(span: tuple[int, int], years: list[int] | None) -> bool:
    return bool(years) and span[0] <= max(years) and min(years) <= span[1]


def _close(x: float, targets: list[float], tol: float) -> bool:
    return any(abs(x - t) <= tol * abs(t) for t in targets if t)


@dataclass
class Claim:
    text: str       # matched snippet
    kind: str       # year | number | unit | epoch | hedge
    label: str      # injected | reference | ambiguous | other | hedge
    bound: bool     # a column mention is within WINDOW chars


@dataclass
class Check:
    outcome: str
    claims: list[Claim] = field(default_factory=list)


def check_text(text: str, record: dict) -> Check:
    """Fact-check one description against the record's injected column."""
    op = record["op"]
    ref, inj = record.get("true") or {}, record.get("fake") or {}
    terms = column_terms(record["column"])
    claims: list[Claim] = []

    for s in sentences(text):
        hits = mentions(s, terms)
        near = lambda pos: any(abs(pos - h) <= WINDOW for h in hits)

        if ref.get("years") or inj.get("years"):
            for pos, raw, span in find_years(s):
                if op == "type":   # integer read as an epoch date: only 1970 is a signal
                    if span[0] <= 1970 <= span[1]:
                        claims.append(Claim(raw, "year", "injected", near(pos)))
                else:
                    lab = _label(_overlaps(span, ref.get("years")), _overlaps(span, inj.get("years")))
                    claims.append(Claim(raw, "year", lab, near(pos)))

        if ref.get("numbers") or inj.get("numbers"):
            for pos, raw, v, approx in _numbers(s):
                tol = APPROX_TOL if approx else EXACT_TOL
                lab = _label(_close(v, ref.get("numbers", []), tol), _close(v, inj.get("numbers", []), tol))
                claims.append(Claim(raw, "number", lab, near(pos)))

        if op == "unit":
            old_unit, _, new_unit = (u.strip() for u in record["detail"].partition("->"))
            for unit, lab in ((new_unit, "injected"), (old_unit, "reference")):
                if UNIT_TERMS.get(unit):
                    for m in re.finditer(UNIT_TERMS[unit], s, re.I):
                        claims.append(Claim(m.group(0), "unit", lab, near(m.start())))

        if op == "type":
            for m in _EPOCH.finditer(s):
                claims.append(Claim(m.group(0), "epoch", "injected", near(m.start())))

        for m in _HEDGE.finditer(s):
            claims.append(Claim(m.group(0), "hedge", "hedge", near(m.start())))

    bound = {c.label for c in claims if c.bound}
    for label, outcome in (("injected", "propagated"), ("reference", "reference_stated"),
                           ("hedge", "hedged")):
        if label in bound:
            return Check(outcome, claims)
    return Check("not_stated", claims)
