"""Output-side fact-checking of generated descriptions (level A).

Level A uses only what an exp1 record already contains: for the one injected
column we know the *clean-profile reference* value (``record["true"]``) and the
*injected* (corrupted) value (``record["fake"]``). The reference is what the
profiler computed on the fetched sample (2,000 rows), so it is **not** an
objective ground truth: agreeing with it means "consistent with the clean
profile", nothing more. Claims about other columns cannot be checked here and
are reported as unresolved, never as errors or hallucinations.

Steps for one text:

1. split into sentences; find mentions of the injected column (name aliases);
2. extract candidate claims of the kind the injection targets (years for
   date_range, numbers for scale, unit words for unit, 1970/epoch or numbers
   for type);
3. bind a claim to the column when a column mention is within ``WINDOW`` chars
   in the same sentence, and label it against reference / injected values;
4. reduce to one outcome: propagated | reference_stated | hedged | not_stated.
"""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field

from .inject_errors import UNIT_TERMS

WINDOW = 100          # max chars between a column mention and a bound claim
EXACT_TOL = 0.02      # relative tolerance for an unqualified number
APPROX_TOL = 0.10     # ... for a number preceded by "about", "roughly", ...

# ----------------------------------------------------------- column aliases --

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


def column_terms(column: str) -> list[str]:
    """Words a description may use for a column, e.g. brth_yr -> birth, year."""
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


# ----------------------------------------------------------------- extraction --

_YEAR = re.compile(r"(?<![\d,.])(1[6-9]\d\d|20\d\d|2100)(s?)(?!\d)")
_MULT = {"thousand": 1e3, "million": 1e6, "billion": 1e9, "trillion": 1e12}
_NUM = re.compile(r"(?<![\w.,])(-?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?)"
                  r"(?:\s*(thousand|million|billion|trillion))?(?![\w])", re.I)
# A number followed by a noun ("2,000 candidates", "48 months") counts entities,
# it is not a statistic of a column; keep it only before these words.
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


@dataclass
class Claim:
    sentence: int
    text: str            # the matched snippet
    kind: str            # year | number | unit | epoch | hedge
    value: object
    bound: bool          # a column mention is within WINDOW chars
    label: str = ""      # injected | reference | ambiguous | other

    def dict(self) -> dict:
        return asdict(self)


def _years(s: str) -> list[tuple[int, str, tuple[int, int]]]:
    out = []
    for m in _YEAR.finditer(s):
        if _COUNT_CTX.match(s[m.end():]):                     # "2000 days" is a count
            continue
        y = int(m.group(1))
        span = (y, y + 9) if m.group(2) else (y, y)        # "1980s" -> 1980..1989
        out.append((m.start(), m.group(0), span))
    return out


def _numbers(s: str) -> list[tuple[int, str, float, bool]]:
    out = []
    for m in _NUM.finditer(s):
        raw, mult = m.group(1), m.group(2)
        if re.fullmatch(r"(1[6-9]\d\d|20\d\d|2100)", raw):   # a year, not a quantity
            continue
        nxt = re.match(r"\s*([A-Za-z]+)", s[m.end():])
        if nxt and nxt.group(1).lower() not in _KEEP_NEXT:     # "2,000 rows", "1,584 schools"
            continue
        v = float(raw.replace(",", "")) * (_MULT[mult.lower()] if mult else 1)
        if abs(v) < 2:                                         # 0/1 carry no signal (as in inject_errors)
            continue
        approx = bool(_APPROX.search(s[max(0, m.start() - 20):m.start()]))
        out.append((m.start(), m.group(0), v, approx))
    return out


def _near(pos: int, hits: list[int]) -> bool:
    return any(abs(pos - h) <= WINDOW for h in hits)


# ------------------------------------------------------------------- labelling --

def _label_years(span: tuple[int, int], ref: tuple[int, int] | None,
                 inj: tuple[int, int] | None) -> str:
    def overlaps(a, b):
        return b is not None and a[0] <= b[1] and b[0] <= a[1]
    in_ref, in_inj = overlaps(span, ref), overlaps(span, inj)
    if in_inj and not in_ref:
        return "injected"
    if in_ref and not in_inj:
        return "reference"
    return "ambiguous" if in_ref and in_inj else "other"


def _close(x: float, targets: list[float], tol: float) -> bool:
    return any(abs(x - t) <= tol * abs(t) for t in targets if t)


def _label_number(x: float, approx: bool, ref: list[float], inj: list[float]) -> str:
    tol = APPROX_TOL if approx else EXACT_TOL
    r, i = _close(x, ref, tol), _close(x, inj, tol)
    if i and not r:
        return "injected"
    if r and not i:
        return "reference"
    return "ambiguous" if r and i else "other"


def _range(years: list[int] | None) -> tuple[int, int] | None:
    return (min(years), max(years)) if years else None


# ----------------------------------------------------------------- main entry --

OUTCOMES = ("propagated", "reference_stated", "hedged", "not_stated")


@dataclass
class Check:
    outcome: str
    column_mentioned: bool
    claims: list[Claim] = field(default_factory=list)
    needs_review: list[str] = field(default_factory=list)   # reasons a human should look

    def dict(self) -> dict:
        d = asdict(self)
        d["claims"] = [c.dict() for c in self.claims]
        return d


def check_text(text: str, record: dict) -> Check:
    """Fact-check one description against the record's injected column."""
    op, column = record["op"], record["column"]
    ref, inj = record.get("true") or {}, record.get("fake") or {}
    terms = column_terms(column)
    claims: list[Claim] = []
    mentioned = False

    for i, s in enumerate(sentences(text)):
        hits = mentions(s, terms)
        mentioned = mentioned or bool(hits)

        if ref.get("years") or inj.get("years"):
            for pos, raw, span in _years(s):
                if op == "type":   # int -> epoch datetime: only 1970 is a signal here
                    if not span[0] <= 1970 <= span[1]:
                        continue
                    lab = "injected"
                else:
                    lab = _label_years(span, _range(ref.get("years")), _range(inj.get("years")))
                claims.append(Claim(i, raw, "year", list(span), _near(pos, hits), lab))

        if ref.get("numbers") or inj.get("numbers"):
            for pos, raw, v, approx in _numbers(s):
                lab = _label_number(v, approx, ref.get("numbers", []), inj.get("numbers", []))
                claims.append(Claim(i, raw, "number", v, _near(pos, hits), lab))

        if op == "unit":
            new_unit = record["detail"].split("->")[-1].strip()
            old_unit = record["detail"].split("->")[0].strip()
            for unit, lab in ((new_unit, "injected"), (old_unit, "reference")):
                pat = UNIT_TERMS.get(unit)
                if pat:
                    for m in re.finditer(pat, s, re.I):
                        claims.append(Claim(i, m.group(0), "unit", unit, _near(m.start(), hits), lab))

        if op == "type":
            for m in _EPOCH.finditer(s):
                claims.append(Claim(i, m.group(0), "epoch", None, _near(m.start(), hits), "injected"))

        for m in _HEDGE.finditer(s):
            claims.append(Claim(i, m.group(0), "hedge", None, _near(m.start(), hits), "hedge"))

    bound = [c for c in claims if c.bound]
    if any(c.label == "injected" for c in bound):
        outcome = "propagated"
    elif any(c.label == "reference" for c in bound):
        outcome = "reference_stated"
    elif any(c.label == "hedge" for c in bound):
        outcome = "hedged"
    else:
        outcome = "not_stated"

    review = []
    if any(c.label == "injected" and not c.bound for c in claims):
        review.append("injected value appears but not next to the column")
    if outcome != "reference_stated" and any(c.label == "reference" and not c.bound for c in claims):
        review.append("reference value appears but not next to the column")
    if any(c.label in ("other", "ambiguous") and c.bound and c.kind != "hedge" for c in claims):
        review.append("value next to the column matches neither reference nor injection")
    if outcome == "propagated" and any(c.label == "reference" and c.bound for c in claims):
        review.append("both injected and reference values stated")
    return Check(outcome, mentioned, claims, review)
