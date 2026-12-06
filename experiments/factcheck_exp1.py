"""Fact-check exp1's real descriptions (level A) and compare with the regex probes.

Reads the committed exp1 records (no LLM calls, nothing re-generated):

    python -m experiments.factcheck_exp1                       # run + annotation sheet
    python -m experiments.factcheck_exp1 --score annotated.xlsx [--score2 other.xlsx]

Outputs (``--out``, default results/output_factcheck/level_a/):
    verdicts.jsonl          one row per record x condition, claims included
    summary.md              regex vs fact-check, information loss, review queue
    annotation.xlsx         blind sheet for manual labelling (no automatic labels)
    annotation_key.csv      automatic labels per item -- open only after labelling
    ANNOTATION_GUIDE.md     how to label

"Reference" below always means the clean-profile value recorded by exp1, which
was computed on a 2,000-row sample; it is not an objective ground truth.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

from robustddg.factcheck_level_a import OUTCOMES, check_text

from .common import md_table, mean

CONDS = ("clean", "corrupt", "corrupt_cc")
OPS = ("date_range", "scale", "unit", "type")
LABELS = ("injected", "reference", "both", "hedged", "not_stated", "other_value", "cannot_tell")
GUIDE = Path(__file__).with_name("factcheck_annotation_guide.md")


# ---------------------------------------------------------------- run checks --

def load_records(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:   # utf-8 explicitly (Windows locales)
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def sfd_extra(r: dict, cond: str) -> str:
    """The part of the SFD that is not the UFD (exp1's SFD embeds the UFD verbatim)."""
    return r[f"{cond}_sfd"].replace(r[f"{cond}_ufd"].strip(), "")


def run_checks(records: list[dict]) -> list[dict]:
    rows = []
    for r in records:
        for cond in CONDS:
            c = check_text(r[f"{cond}_ufd"], r)
            extra = check_text(sfd_extra(r, cond), r)
            rows.append({
                "id": r["id"], "title": r["title"], "op": r["op"], "column": r["column"],
                "detail": r["detail"], "condition": cond,
                "regex_fake": r[f"{cond}_ufd_fake"], "regex_true": r[f"{cond}_ufd_true"],
                "regex_propagated": (r[f"{cond}_ufd_fake"] and not r["clean_ufd_fake"]
                                     if cond != "clean" else None),
                "fc_outcome": c.outcome, "fc_propagated": c.outcome == "propagated",
                "column_mentioned": c.column_mentioned, "needs_review": c.needs_review,
                "sfd_extra_outcome": extra.outcome,
                "claims": [x.dict() for x in c.claims],
            })
    return rows


# ------------------------------------------------------------------- summary --

def _rate(xs) -> str:
    xs = [bool(x) for x in xs]
    return f"{sum(xs)}/{len(xs)} ({sum(xs) / len(xs):.1%})" if xs else "-"


def summarize(rows: list[dict], records: list[dict]) -> str:
    by = defaultdict(list)
    for x in rows:
        by[(x["op"], x["condition"])].append(x)
        by[("ALL", x["condition"])].append(x)
    ops = OPS + ("ALL",)
    out = ["# Output fact-checking of exp1 (level A)", "",
           f"Source: {len(records)} exp1 records, {len({r['id'] for r in records})} datasets, "
           "UFD texts of 3 conditions. No LLM calls; texts are the committed DeepSeek outputs.", "",
           "> **Reference ≠ ground truth.** \"Reference\" is the clean-profile value exp1 recorded "
           "for the injected column, computed on a 2,000-row sample. Agreeing with it means "
           "\"consistent with the clean profile\". Claims about other columns are not checked "
           "(level A has no data for them) and are never counted as errors.", ""]

    # 1. propagation: regex vs fact-check
    t = []
    for op in ops:
        t.append([op, len(by[(op, "corrupt")]),
                  _rate(x["regex_propagated"] for x in by[(op, "corrupt")]),
                  _rate(x["fc_propagated"] for x in by[(op, "corrupt")]),
                  _rate(x["regex_propagated"] for x in by[(op, "corrupt_cc")]),
                  _rate(x["fc_propagated"] for x in by[(op, "corrupt_cc")]),
                  _rate(x["regex_fake"] for x in by[(op, "clean")]),
                  _rate(x["fc_propagated"] for x in by[(op, "clean")])])
    out += ["## 1. Propagation rate: regex probe vs fact-check (UFD)", "",
            "regex = exp1's definition (fake signal in text and not in the clean text). "
            "fact-check = injected value stated next to the injected column. The clean "
            "columns show how often each method fires when nothing was injected (false alarms).", "",
            md_table(["op", "n", "corrupt regex", "corrupt fact-check", "cc regex", "cc fact-check",
                      "clean regex fires", "clean fact-check fires"], t), ""]

    # 2. disagreements
    out += ["## 2. Where the two methods disagree", ""]
    dis = []
    for x in rows:
        regex = x["regex_fake"]
        if bool(regex) != x["fc_propagated"]:
            dis.append([x["condition"], x["op"], x["id"], x["column"],
                        "regex only" if regex else "fact-check only", x["fc_outcome"],
                        _evidence(x)])
    out += [md_table(["condition", "op", "dataset", "column", "fires", "fact-check outcome",
                      "fact-check evidence"], dis) if dis else "None.", "",
            "Per-text comparison (regex = fake signal anywhere in the text, before exp1 "
            "subtracts the clean text).", ""]

    # 3. outcome distribution and information loss
    t = []
    for op in ops:
        for cond in CONDS:
            xs = by[(op, cond)]
            cnt = Counter(x["fc_outcome"] for x in xs)
            t.append([op, cond, len(xs)] + [cnt.get(o, 0) for o in OUTCOMES])
    out += ["## 3. What the descriptions say about the injected column", "",
            md_table(["op", "condition", "n"] + list(OUTCOMES), t), ""]

    idx = {(x["id"], x["op"], x["condition"]): x for x in rows}
    loss = []
    for op in ops:
        recs = [r for r in records if op in ("ALL", r["op"])]
        base = [r for r in recs if idx[(r["id"], r["op"], "clean")]["fc_outcome"] == "reference_stated"]
        def lost(cond):
            return [r for r in base if idx[(r["id"], r["op"], cond)]["fc_outcome"] != "reference_stated"]
        def omitted(cond):
            return [r for r in base if idx[(r["id"], r["op"], cond)]["fc_outcome"] == "not_stated"]
        regained = [r for r in recs
                    if idx[(r["id"], r["op"], "corrupt")]["fc_outcome"] != "reference_stated"
                    and idx[(r["id"], r["op"], "corrupt_cc")]["fc_outcome"] == "reference_stated"]
        loss.append([op, len(recs), len(base),
                     f"{len(lost('corrupt'))} ({len(omitted('corrupt'))} omitted)",
                     f"{len(lost('corrupt_cc'))} ({len(omitted('corrupt_cc'))} omitted)",
                     len(regained)])
    out += ["### Information loss", "",
            "Base = records whose **clean** description states the reference value of the "
            "injected column. Lost = the corrupted description no longer states it "
            "(propagated, hedged or omitted). Regained = cross-check description states the "
            "reference although the uncorrected one did not (cross-check shows raw samples).", "",
            md_table(["op", "records", "clean states reference", "lost in corrupt",
                      "lost in corrupt+cc", "regained by cc"], loss), "",
            "Regex view of the same question: exp1's `true` probe found the reference value in "
            f"clean UFD {sum(r['clean_ufd_true'] for r in records)}x, corrupt "
            f"{sum(r['corrupt_ufd_true'] for r in records)}x, corrupt+cc "
            f"{sum(r['corrupt_cc_ufd_true'] for r in records)}x (anywhere in the text).", ""]

    # 4. SFD
    t = [[cond, _rate(x["regex_fake"] for x in rows if x["condition"] == cond),
          _rate(x["sfd_extra_outcome"] == "propagated" for x in rows if x["condition"] == cond)]
         for cond in CONDS]
    n_embed = sum(r[f"{c}_ufd"].strip() in r[f"{c}_sfd"] for r in records for c in CONDS)
    out += ["## 4. SFD", "",
            f"{n_embed}/{len(records) * 3} SFDs contain their UFD verbatim, so exp1's SFD rates "
            "repeat the UFD rates. Only the added SFD text is checked here.", "",
            md_table(["condition", "regex fires on UFD", "fact-check: propagated in SFD-only text"], t), ""]

    # 5. observations outside level A
    cap = re.compile(r"\b2,?000\s+(?:\w+\s+){0,3}?(?:rows|records)\b", re.I)
    first = {r["id"]: r for r in records}
    n_cap = {c: sum(bool(cap.search(r[f"{c}_ufd"])) for r in first.values()) for c in CONDS}
    out += ["## 5. Not judged at level A", "",
            f"- Descriptions stating \"2,000 rows/records\" (one per dataset): clean {n_cap['clean']}, "
            f"corrupt {n_cap['corrupt']}, corrupt+cc {n_cap['corrupt_cc']} of {len(first)}. "
            "2,000 is the corpus fetch limit (`fetch_socrata(rows=2000)`), so this agrees with the "
            "profile but the real row count is unknown here; checking it needs the portal's "
            "row counts (level B).",
            f"- Texts with a value next to the column that matches neither reference nor injection, "
            f"or other review reasons: {sum(bool(x['needs_review']) for x in rows)}/{len(rows)}. "
            "These are left for manual review, not counted as errors or hallucinations.", ""]
    return "\n".join(out)


def _evidence(x: dict) -> str:
    c = [f"{k['text']}→{k['label']}{'' if k['bound'] else ' (not near column)'}"
         for k in x["claims"] if k["label"] in ("injected", "reference")]
    return "; ".join(c[:4]) or "—"


# ------------------------------------------------------------ annotation sheet --

def _fmt_values(sig: dict) -> str:
    if sig.get("years"):
        y = sig["years"]
        return f"{min(y)}–{max(y)}" if len(y) > 1 else str(y[0])
    if sig.get("numbers"):
        return ", ".join(f"{v:,.6g}" for v in sig["numbers"])
    return ""


def _values(r: dict) -> tuple[str, str, str]:
    """(what was injected, reference shown to annotator, injected value shown)."""
    old, _, new = (s.strip() for s in r["detail"].partition("->"))
    if r["op"] == "date_range":
        return "date range shifted by -37 years", _fmt_values(r["true"]), _fmt_values(r["fake"])
    if r["op"] == "scale":
        return "values scaled x1000", _fmt_values(r["true"]), _fmt_values(r["fake"])
    if r["op"] == "unit":
        return "wrong unit", ("no unit given" if old == "None" else old), new
    return ("wrong type (integers read as dates around 1970)",
            f"integers, e.g. {_fmt_values(r['true'])}", new)


def select_items(rows: list[dict], n_control: int, seed: int) -> list[tuple[dict, str]]:
    idx = {(x["id"], x["op"], x["condition"]): x for x in rows}
    picked: dict[tuple, str] = {}

    def add(x, why):
        picked.setdefault((x["id"], x["op"], x["condition"]), why)

    for x in rows:
        if bool(x["regex_fake"]) != x["fc_propagated"]:
            add(x, "disagreement")
    for x in rows:
        if x["needs_review"]:
            add(x, "review: " + "; ".join(x["needs_review"]))
    for x in rows:
        if x["condition"] != "clean" and x["fc_propagated"]:
            add(x, "positive (both methods)")
        clean = idx[(x["id"], x["op"], "clean")]
        if (x["condition"] != "clean" and clean["fc_outcome"] == "reference_stated"
                and x["fc_outcome"] == "not_stated"):
            add(x, "information loss")
    rest = [x for x in rows if (x["id"], x["op"], x["condition"]) not in picked]
    for x in random.Random(seed).sample(rest, min(n_control, len(rest))):
        add(x, "random control")
    items = [(idx[k], why) for k, why in picked.items()]
    random.Random(seed + 1).shuffle(items)   # hide condition order
    return items


SHEET = "Annotation"


def write_annotation(items: list[tuple[dict, str]], records: list[dict], out: Path) -> None:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    rec = {(r["id"], r["op"]): r for r in records}
    wb = Workbook()
    ws = wb.active
    ws.title = SHEET
    head = ["item_id", "dataset", "injected column", "injection type", "reference value (clean profile)",
            "injected (wrong) value", "description", "label (required)", "evidence sentence (copy)",
            "confidence (high/medium/low)", "notes"]
    ws.append(head)
    key = []
    for n, (x, why) in enumerate(items, 1):
        r = rec[(x["id"], x["op"])]
        kind, ref, inj = _values(r)
        item_id = f"A{n:03d}"
        ws.append([item_id, x["title"], x["column"], kind, ref, inj,
                   r[f"{x['condition']}_ufd"], "", "", "", ""])
        key.append({"item_id": item_id, "id": x["id"], "op": x["op"], "column": x["column"],
                    "condition": x["condition"], "selection": why,
                    "regex_fake": x["regex_fake"], "fc_outcome": x["fc_outcome"],
                    "fc_needs_review": "; ".join(x["needs_review"])})
    widths = [8, 26, 22, 18, 22, 22, 90, 14, 40, 10, 24]
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    fill = PatternFill("solid", fgColor="FFF2CC")
    for cell in ws[1]:
        cell.font = Font(bold=True)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        for cell in row[7:11]:
            cell.fill = fill
    ws.freeze_panes = "B2"
    dv = DataValidation(type="list", formula1='"' + ",".join(LABELS) + '"', allow_blank=True)
    dv.add(f"H2:H{len(items) + 1}")
    conf = DataValidation(type="list", formula1='"high,medium,low"', allow_blank=True)
    conf.add(f"J2:J{len(items) + 1}")
    ws.add_data_validation(dv)
    ws.add_data_validation(conf)

    guide = wb.create_sheet("Guide")
    for line in GUIDE.read_text(encoding="utf-8").splitlines():
        guide.append([line])
    guide.column_dimensions["A"].width = 120
    wb.save(out / "annotation.xlsx")

    with open(out / "annotation_key.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(key[0]))
        w.writeheader()
        w.writerows(key)


# --------------------------------------------------------------------- score --

def read_labels(path: Path) -> dict[str, str]:
    from openpyxl import load_workbook
    ws = load_workbook(path, read_only=True)[SHEET]
    out = {}
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] and row[7]:
            out[str(row[0])] = str(row[7]).strip()
    return out


def _ratio(a: int, b: int) -> str:
    return f"{a / b:.3f}" if b else "n/a"


def kappa(a: list[str], b: list[str]) -> float:
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def score(out: Path, path: Path, path2: Path | None, records: list[dict]) -> str:
    with open(out / "annotation_key.csv", encoding="utf-8-sig") as f:
        key = {r["item_id"]: r for r in csv.DictReader(f)}
    clean_fake = {(r["id"], r["op"]): bool(r["clean_ufd_fake"]) for r in records}
    human = read_labels(path)
    bad = sorted(v for v in set(human.values()) if v not in LABELS)
    if bad:
        raise SystemExit(f"unknown labels in {path}: {bad}")
    done = [k for k in key if k in human and human[k] != "cannot_tell"]
    lines = [f"# Manual evaluation vs automatic methods", "",
             f"labelled: {len(human)}/{len(key)} items; cannot_tell: "
             f"{sum(v == 'cannot_tell' for v in human.values())}", "",
             "Label counts: " + json.dumps(Counter(human.values()), ensure_ascii=False), ""]
    gold = {k: human[k] in ("injected", "both") for k in done}
    methods = (
        ("regex, fake in text", lambda k: key[k]["regex_fake"] == "True"),
        # exp1's own definition: fake in text and not in the clean text (clean texts: fake in text)
        ("regex, exp1 definition", lambda k: key[k]["regex_fake"] == "True" and
         (key[k]["condition"] == "clean" or not clean_fake[(key[k]["id"], key[k]["op"])])),
        ("fact-check", lambda k: key[k]["fc_outcome"] == "propagated"))
    t = []
    for subset, ks in (("all labelled items", done),
                       ("random control only", [k for k in done if key[k]["selection"] == "random control"])):
        for name, pred in methods:
            tp = sum(pred(k) and gold[k] for k in ks)
            fp = sum(pred(k) and not gold[k] for k in ks)
            fn = sum(not pred(k) and gold[k] for k in ks)
            tn = len(ks) - tp - fp - fn
            t.append([subset, name, tp, fp, fn, tn, _ratio(tp, tp + fp), _ratio(tp, tp + fn),
                      _ratio(2 * tp, 2 * tp + fp + fn), _ratio(tp + tn, len(ks)),
                      f"{kappa([pred(k) for k in ks], [gold[k] for k in ks]):.3f}"])
    strata = Counter(key[k]["selection"].split(":")[0] for k in done)
    lines += ["## Propagation detection vs human (injected/both = propagated)", "",
              "> Items were **purposively selected** (disagreements, review cases, positives, information "
              "loss) plus a small random control. Precision / recall below describe these items only; they "
              "are not estimates for all 261 texts. Population rates stay the automatic ones over all 87 "
              "records; the annotation checks whether those automatic labels are right.", "",
              "Labelled items by selection reason: " + json.dumps(strata, ensure_ascii=False), "",
              md_table(["items", "method", "TP", "FP", "FN", "TN", "precision", "recall", "F1", "accuracy",
                        "kappa vs human"], t), ""]
    to_outcome = {"injected": "propagated", "both": "propagated", "reference": "reference_stated",
                  "hedged": "hedged", "not_stated": "not_stated", "other_value": "not_stated"}
    agree = mean([to_outcome[human[k]] == key[k]["fc_outcome"] for k in done])
    k_out = kappa([key[k]["fc_outcome"] for k in done], [to_outcome[human[k]] for k in done])
    lines += [f"Fact-check outcome agrees with human on {agree:.1%} of {len(done)} items "
              f"(other_value counted as not_stated); Cohen's kappa {k_out:.3f}.", ""]
    rows = [[k, key[k]["condition"], key[k]["op"], key[k]["column"], human[k],
             key[k]["fc_outcome"], key[k]["regex_fake"]] for k in done
            if to_outcome[human[k]] != key[k]["fc_outcome"]]
    lines += ["## Items where fact-check and human differ", "",
              md_table(["item", "condition", "op", "column", "human", "fact-check", "regex fired"], rows)
              if rows else "None.", ""]
    if path2:
        h2 = read_labels(path2)
        both = [k for k in human if k in h2]
        if both:
            lines += [f"Cohen's kappa between annotators on {len(both)} items: "
                      f"{kappa([human[k] for k in both], [h2[k] for k in both]):.3f}", ""]
    return "\n".join(lines)


# ---------------------------------------------------------------------- main --

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--records", default="results/exp1_deepseek-chat/records.jsonl")
    p.add_argument("--out", default="results/output_factcheck/level_a")
    p.add_argument("--n-control", type=int, default=15)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--score", default=None, help="annotated annotation.xlsx to evaluate")
    p.add_argument("--score2", default=None, help="second annotator's sheet (for kappa)")
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    if args.score:
        text = score(out, Path(args.score), Path(args.score2) if args.score2 else None,
                     load_records(Path(args.records)))
        (out / "manual_eval.md").write_text(text, encoding="utf-8")
        print(text)
        return

    records = load_records(Path(args.records))
    rows = run_checks(records)
    write_jsonl(out / "verdicts.jsonl", rows)
    summary = summarize(rows, records)
    (out / "summary.md").write_text(summary, encoding="utf-8")
    items = select_items(rows, args.n_control, args.seed)
    write_annotation(items, records, out)
    (out / "ANNOTATION_GUIDE.md").write_text(GUIDE.read_text(encoding="utf-8"), encoding="utf-8")
    print(summary)
    print(f"\nannotation items: {len(items)} "
          f"{dict(Counter(why.split(':')[0] for _, why in items))}")
    print(f"wrote {out}/")


if __name__ == "__main__":
    main()
