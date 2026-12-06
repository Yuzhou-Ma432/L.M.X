"""Level-B fact-check of exp1: raw sample, full portal data and recovered prompts.

    python -m experiments.factcheck_levelb --data D:/BigData/experiment_data
    python -m experiments.factcheck_levelb --data ... --offline          # reuse portal snapshot
    python -m experiments.factcheck_levelb --score results/output_factcheck/level_b/annotation_v2.xlsx

Needs the exp1 corpus (<data>/corpus) and LLM cache (<data>/llm). The cache is
only read (`replay.CacheOnlyLLM`); a miss is reported, never sent to an API.
The portal (NYC Open Data, public) is queried once for full-dataset row counts
and column ranges and saved as portal_snapshot.json.

Level-A results (results/output_factcheck/level_a/) are read, never overwritten.
Writes to results/output_factcheck/level_b/.
"""
from __future__ import annotations

import argparse
import csv
import json
import random
import warnings
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from robustddg.factcheck_level_a import check_text
from robustddg.inject_errors import present
from robustddg.factcheck_level_b import (classify_row_claim, column_line, load_or_fetch_portal, recompute_reference,
                              row_claims, sample_facts, year_claims)
from robustddg.factcheck_replay import CacheMiss, CacheOnlyLLM, load_corpus, replay_dataset

from .common import md_table
from .factcheck_exp1 import kappa, load_records, write_jsonl

CONDS = ("clean", "corrupt", "corrupt_cc")
ROW_LABELS = ("as_dataset_total", "as_sample", "unclear_scope", "not_row_count", "cannot_tell")
YEAR_LABELS = ("consistent", "inconsistent", "not_about_data", "unverifiable", "cannot_tell")
GUIDE = Path(__file__).with_name("factcheck_levelb_annotation_guide.md")
SHEET_B, SHEET_C = "B_row_counts", "C_years"


def _pct(k: int, n: int) -> str:
    return f"{k}/{n} ({k / n:.1%})" if n else "0/0"


# --------------------------------------------------------------------- replay --

def replay_all(data: list[dict], records: list[dict], cache: Path) -> tuple[dict, dict]:
    """Replay exp1 from cache. Returns ({(id, op, cond): run}, stats)."""
    llm = CacheOnlyLLM(cache)
    by = {(r["id"], r["op"]): r for r in records}
    runs, stats = {}, {"matched": 0, "differ": [], "miss": [], "no_injection": []}
    for d in data:
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                rep = replay_dataset(d, llm)
        except CacheMiss:
            stats["miss"].append(d["id"])
            continue
        if not rep["ops"]:
            stats["no_injection"].append(d["id"])
        for op, o in rep["ops"].items():
            r = by.get((d["id"], op))
            if r is None:
                stats["differ"].append(f"{d['id']}/{op}: no record")
                continue
            same = (all(o["injection"][k] == r[k] for k in ("column", "field", "fake", "true", "detail"))
                    and all(x[c] == r[f"{n}_{c}"] for n, x in (("clean", rep["clean"]), ("corrupt", o["corrupt"]),
                                                               ("corrupt_cc", o["corrupt_cc"]))
                            for c in ("ufd", "sfd")))
            if same:
                stats["matched"] += 1
                runs[(d["id"], op, "clean")] = rep["clean"]
                runs[(d["id"], op, "corrupt")] = o["corrupt"]
                runs[(d["id"], op, "corrupt_cc")] = o["corrupt_cc"]
            else:
                stats["differ"].append(f"{d['id']}/{op}")
    stats["calls"], stats["hits"] = len(llm.log), sum(c["hit"] for c in llm.log)
    return runs, stats


# -------------------------------------------------------------------- analysis --

def analyse(records, data, runs, portal, sample_time: dict[str, float]) -> dict:
    df_of = {d["id"]: d["df"] for d in data}
    sfacts = {i: sample_facts(df) for i, df in df_of.items()}
    out = {"reference": [], "injected": [], "rows": [], "years": []}
    status = {i: portal_status(portal["datasets"].get(i, {}), sample_time.get(i)) for i in df_of}

    for r in records:
        ref = recompute_reference(r, df_of[r["id"]])
        st = status[r["id"]]
        pcol = portal["datasets"].get(r["id"], {}).get("columns", {}).get(r["column"], {})
        key = "years" if r["true"].get("years") else "numbers"
        pv = pcol.get(key)
        if ref["agrees"] is None:
            full = "no_checkable_value"          # unit records
        elif st["unverifiable"]:
            full = "portal_unverifiable"
        elif pv is None:
            full = "portal_column_unavailable"
        elif key == "years":
            full = "same" if tuple(pv) == (min(r["true"]["years"]), max(r["true"]["years"])) else "sample_differs_from_full"
        else:
            full = ("same" if all(abs(a - b) <= 0.001 * max(abs(b), 1) for a, b in zip(pv, ref["recomputed"]))
                    else "sample_differs_from_full")
        if full == "sample_differs_from_full" and st["portal_updated_after_est_sample"]:
            full = "sample_differs_from_full_portal_updated"   # may be a data update; never a profiler/LLM verdict
        out["reference"].append({"id": r["id"], "op": r["op"], "column": r["column"], "reference": r["true"],
                                 **ref, "portal": pv,
                                 "portal_note": st["unverifiable"] or pcol.get("unavailable") or pcol.get("error"),
                                 "vs_full_dataset": full, **st})

        for cond in CONDS:
            run = runs.get((r["id"], r["op"], cond))
            if run is None:
                continue
            line = column_line(run["profile_text"], r["column"])
            # unit: look only at the "Unit..." part (the "%" pattern matched "Missing values: 0.0%")
            probe = (line[line.find("Unit"):] if "Unit" in line else "") if r["op"] == "unit" else line
            text = r[f"{cond}_ufd"]
            c = check_text(text, r)
            out["injected"].append({
                "id": r["id"], "op": r["op"], "column": r["column"], "condition": cond,
                "fc_outcome": c.outcome, "regex_fake": r[f"{cond}_ufd_fake"],
                "fake_in_prompt_line": present(probe, r["fake"]) if cond != "clean" else False,
                "reference_in_prompt_line": present(probe, r["true"]),
                "prompt_says_uncertain": "uncertain" in line,
                "desc_says_uncertain": "uncertain" in text.lower(),
                "withheld_columns": sorted({f["column"] for f in run["flags"]}),
                "prompt_line": line})

    for d in data:
        i = d["id"]
        p, st = portal["datasets"].get(i, {}), status[i]
        portal_n = None if st["unverifiable"] else p.get("n_rows")
        pyears = (None if st["unverifiable"] else
                  {c: v.get("years") for c, v in p["columns"].items() if v.get("years")})
        recs = [r for r in records if r["id"] == i]
        texts = {}   # each distinct (condition, text) once; clean is shared by a dataset's records
        for r in recs:
            for cond in CONDS:
                if (r["id"], r["op"], cond) in runs:
                    k = r[f"{cond}_ufd"]
                    texts.setdefault((cond if cond == "clean" else f"{cond}:{r['op']}", k),
                                     (r, cond, runs[(r["id"], r["op"], cond)]))
        for (label, text), (r, cond, run) in texts.items():
            for rc in row_claims(text, sfacts[i]["n_rows"]):
                out["rows"].append({"id": i, "title": d["title"], "condition": cond, "op": None if cond == "clean" else r["op"],
                                    **rc, "sample_n": sfacts[i]["n_rows"], "portal_n": portal_n,
                                    "rows_in_prompt": f"Rows: {sfacts[i]['n_rows']}." in run["ufd_prompt"],
                                    "auto_scope": "as_sample" if rc["qualified"] else "as_dataset_total",
                                    "class": classify_row_claim(rc["value"], rc["qualified"], sfacts[i]["n_rows"], portal_n,
                                                                st["portal_updated_after_est_sample"]),
                                    **st})
            inj = (r["column"], r["fake"]["years"]) if cond != "clean" and r["op"] == "date_range" else None
            for yc in year_claims(text, run["ufd_prompt"], sfacts[i]["temporal"], pyears, inj):
                out["years"].append({"id": i, "title": d["title"], "condition": cond,
                                     "op": None if cond == "clean" else r["op"], **yc,
                                     "sample_temporal": sfacts[i]["temporal"], "portal_temporal": pyears, **st})
    out["sample_facts"] = sfacts
    out["status"] = status
    return out


def portal_status(p: dict, sample_ts: float | None) -> dict:
    """Was the portal dataset reachable, and was it updated after the (estimated) sample time?

    The sample time is the corpus CSV's modification time: an estimate only (copying
    files can change it). Updated-after flags therefore mean "possibly updated".
    """
    upd = p.get("rows_updated_at")
    return {"unverifiable": p.get("unverifiable") or (None if p else "not in portal snapshot"),
            "portal_updated_utc": datetime.fromtimestamp(upd, timezone.utc).isoformat() if upd else None,
            "sample_time_est_utc": datetime.fromtimestamp(sample_ts, timezone.utc).isoformat() if sample_ts else None,
            "portal_updated_after_est_sample": bool(upd and sample_ts and upd > sample_ts)}


# --------------------------------------------------------------------- summary --

REF_COLS = ("same", "sample_differs_from_full", "sample_differs_from_full_portal_updated",
            "portal_column_unavailable", "portal_unverifiable", "no_checkable_value")
ROW_CLASSES = ("sample_size_as_dataset_size", "sample_size_as_dataset_size_portal_updated",
               "sample_size_qualified", "matches_full_dataset", "unverifiable_full_count", "other_number")
YEAR_CATS = ("bound_supported_by_sample", "bound_supported_by_full_only", "injected_error_from_prompt",
             "bound_not_supported", "bound_unverifiable", "unbound")


def summarize(stats, res, portal, records, data) -> str:
    L = ["# Output fact-checking of exp1 — level B", "",
         f"pandas {pd.__version__}. Portal snapshot from {portal['domain']} (per-dataset fetch times in "
         "portal_snapshot.json; first request {0}).".format(portal["fetched_at"]),
         "", "Sources are kept apart: **sample** = the CSV exp1 profiled (recomputed here with plain pandas); "
         "**full dataset** = NYC Open Data at snapshot time; **prompt** = the UFD prompt recovered from the "
         "LLM cache. Only the prompt is what the model actually saw.", "",
         "> **Sample time is an estimate.** It is the corpus CSV's file modification time; the real fetch "
         "time is not recorded (copying files can change it). \"Portal updated after sample\" therefore "
         "means *possibly* updated. Any sample-vs-full difference is reported as such and is never counted "
         "as a profiler or LLM error. A portal that could not be reached makes a claim **unverifiable**, "
         "not wrong.", ""]

    n_ids = len({r["id"] for r in records})
    L += ["## 0. Do the corpus and cache match the 87 records?", "",
          f"- corpus datasets: {len(data)}; record datasets: {n_ids}; without any applicable injection: "
          f"{', '.join(stats['no_injection']) or 'none'}",
          f"- replayed from cache with exp1's own pipeline: **{stats['matched']}/{len(records)} records identical** "
          "(injection record and all six UFD/SFD texts byte-identical)",
          f"- LLM calls replayed: {stats['calls']}, cache hits: {stats['hits']}; datasets with a cache miss: "
          f"{', '.join(stats['miss']) or 'none'}; differing records: {', '.join(stats['differ']) or 'none'}", ""]

    # 1. reference accuracy
    ref = res["reference"]
    t = []
    for op in ("date_range", "scale", "unit", "type", "ALL"):
        xs = [x for x in ref if op in ("ALL", x["op"])]
        chk = [x for x in xs if x["agrees"] is not None]
        full = Counter(x["vs_full_dataset"] for x in xs)
        t.append([op, len(xs), _pct(sum(x["agrees"] for x in chk), len(chk))] + [full.get(c, 0) for c in REF_COLS])
    L += ["## 1. Is the clean-profile reference right?", "",
          "Sample = recompute the injected column's reference (year range, or min/max/mean) from the raw "
          "sample CSV. Full = the same statistics on the whole portal dataset now. A difference means the "
          "sample is not the full dataset (first 2,000 rows, or the data changed since); it is not a "
          "profiler error when the sample recompute agrees.", "",
          md_table(["op", "records", "sample recompute agrees", "full: same", "full: differs",
                    "full: differs, portal possibly updated", "full: column unavailable",
                    "full: portal unverifiable", "no checkable value (unit)"], t), ""]
    diffs = [x for x in ref if x["vs_full_dataset"].startswith("sample_differs")]
    if diffs:
        L += ["Records whose reference (sample) differs from the full dataset:", "",
              md_table(["dataset", "op", "column", "reference (sample)", "full dataset", "portal possibly updated"],
                       [[x["id"], x["op"], x["column"], _fmt(x["reference"]), _fmt_val(x["portal"]),
                         x["portal_updated_after_est_sample"]] for x in diffs]), ""]
    bad = [x for x in ref if x["agrees"] is False]
    if bad:
        L += ["Sample recompute disagrees with the recorded reference:", "",
              md_table(["dataset", "op", "column", "recorded", "recomputed"],
                       [[x["id"], x["op"], x["column"], _fmt(x["reference"]), _fmt_val(x["recomputed"])] for x in bad]), ""]

    st = res["status"]
    rows_t = []
    for d in data:
        i, p = d["id"], portal["datasets"].get(d["id"], {})
        rows_t.append([i, res["sample_facts"][i]["n_rows"],
                       "unverifiable" if st[i]["unverifiable"] else p.get("n_rows"),
                       (st[i]["sample_time_est_utc"] or "?")[:16], (st[i]["portal_updated_utc"] or "?")[:16],
                       st[i]["portal_updated_after_est_sample"]])
    known = [x for x in rows_t if isinstance(x[2], int)]
    capped = [x for x in known if x[2] > x[1]]
    unver = [x[0] for x in rows_t if x[2] == "unverifiable"]
    L += [f"Sample vs full row count: {len(capped)}/{len(known)} reachable datasets are larger on the portal "
          "than the sample exp1 profiled (`fetch_socrata` takes the first 2,000 rows, no ordering). "
          f"Portal unverifiable (requests failed, skipped): {', '.join(unver) or 'none'}.", "",
          md_table(["dataset", "sample rows (profiled)", "full dataset rows", "sample time (UTC, estimated)",
                    "portal rows updated (UTC)", "portal possibly updated after sample"],
                   sorted(rows_t, key=lambda x: (str(x[2]), x[0]))), ""]

    # 2. injected column with prompts
    inj = res["injected"]
    t = []
    for cond in ("corrupt", "corrupt_cc"):
        xs = [x for x in inj if x["condition"] == cond]
        prop = [x for x in xs if x["fc_outcome"] == "propagated"]
        rx = [x for x in xs if x["regex_fake"] and not x["fake_in_prompt_line"]]
        t.append([cond, len(xs), _pct(sum(x["fake_in_prompt_line"] for x in xs), len(xs)),
                  _pct(sum(x["fake_in_prompt_line"] for x in prop), len(prop)),
                  len(rx), ", ".join(f"{x['id']}/{x['op']}" for x in rx) or "—"])
    kept = [x for x in inj if x["condition"] == "corrupt_cc" and x["fake_in_prompt_line"]]
    L += ["## 2. Injected column, checked against the prompt", "",
          "Injected value present in the injected column's line of the UFD prompt (unit: only the \"Unit\" "
          "part of the line is checked):", "",
          md_table(["condition", "n", "injected value in prompt", "of fact-check 'propagated'",
                    "regex fires but injected value not in prompt", "cases"], t), "",
          "Cross-check kept the injected value in: " +
          (", ".join(f"{x['id']}/{x['op']} ({x['column']})" for x in kept) or "none") + ".", ""]

    # 3. information loss with prompts
    by = {(x["id"], x["op"], x["condition"]): x for x in inj}
    base = [x for x in inj if x["condition"] == "clean" and x["fc_outcome"] == "reference_stated"]
    t = []
    for cond in ("corrupt", "corrupt_cc"):
        ys = [by[(x["id"], x["op"], cond)] for x in base if (x["id"], x["op"], cond) in by]
        lost = [y for y in ys if y["fc_outcome"] != "reference_stated"]
        oc = Counter(y["fc_outcome"] for y in lost)
        t.append([cond, len(ys), _pct(len(lost), len(ys)), oc.get("propagated", 0), oc.get("hedged", 0),
                  oc.get("not_stated", 0), _pct(sum(y["reference_in_prompt_line"] for y in lost), len(lost)),
                  sum(y["prompt_says_uncertain"] for y in lost), sum(y["desc_says_uncertain"] for y in lost)])
    cc = [x for x in inj if x["condition"] == "corrupt_cc"]
    other_withheld = [x for x in cc if set(x["withheld_columns"]) - {x["column"]}]
    L += ["## 3. Information loss, checked against the prompt", "",
          "Base = records whose clean description states the reference value (automatic fact-check; "
          "to be confirmed by the v1 annotation). Lost = no longer stated, split by what the text says "
          "instead. \"Reference still in prompt line\" = at least one reference value is still visible in "
          "the column's prompt line.", "",
          md_table(["condition", "base", "lost", "propagated", "hedged", "omitted",
                    "reference still in prompt line", "prompt says uncertain", "description says uncertain"], t), "",
          f"Cross-check withheld facts of other (not injected) columns in {_pct(len(other_withheld), len(cc))} "
          "corrupt+cc prompts.", ""]

    # 4. row counts
    rows = res["rows"]
    t = []
    for cond in CONDS:
        xs = [x for x in rows if x["condition"] == cond]
        cnt = Counter(x["class"] for x in xs)
        t.append([cond, len(xs)] + [cnt.get(k, 0) for k in ROW_CLASSES])
    L += ["## 4. Row-count claims (\"2,000 rows\")", "",
          "Each distinct description once (clean shared per dataset). The detector finds a number + "
          "rows/records (or the sample size + a plural noun); whether the sentence presents it as the "
          "dataset total is judged by hand (sheet B). Classes: sample size stated as dataset size, portal "
          "larger and not updated since the (estimated) sample time; the same on a dataset possibly updated "
          "since (not counted as confirmed); qualified as a sample; matches the full count; full count "
          "unverifiable; other number.", "",
          md_table(["condition", "claims", "sample size as dataset size", "same, portal possibly updated",
                    "sample size, qualified", "matches full dataset", "unverifiable (no portal count)",
                    "other number"], t), "",
          f"`Rows: N.` (sample size, no hint that it is a sample) appears in "
          f"{_pct(sum(x['rows_in_prompt'] for x in rows), len(rows))} of the prompts behind these claims.", ""]

    # 5. years
    ys = res["years"]
    t = [[cond, src] + [sum(1 for y in ys if y["condition"] == cond and y["in_prompt"] == (src == "in prompt")
                            and y["category"] == c) for c in YEAR_CATS]
         for cond in CONDS for src in ("in prompt", "not in prompt")]
    L += ["## 5. Year mentions: bound to a column, prompt vs data", "",
          "A year is bound to the temporal column(s) named in its sentence and must lie inside that "
          "column's range (overlap is not enough; other columns do not count). Unbound years and "
          "bound_not_supported / bound_unverifiable go to manual review (sheet C); none is counted as a "
          "hallucination automatically. \"in prompt\" = the year appears in the prompt the model saw.", "",
          md_table(["condition", "source"] + list(YEAR_CATS), t), ""]
    cand = [y for y in ys if y["category"] in ("bound_not_supported", "bound_unverifiable")]
    if cand:
        L += [md_table(["condition", "dataset", "year", "columns", "category", "in prompt", "sentence"],
                       [[y["condition"], y["id"], y["year"], ", ".join(y["bound_columns"]), y["category"],
                         y["in_prompt"], y["text"][:140]] for y in cand]), ""]
    L += ["## 6. Level A vs level B", "", "See compare_v1_v2.md.", ""]
    return "\n".join(L)


def _fmt(sig: dict) -> str:
    if sig.get("years"):
        return f"{min(sig['years'])}–{max(sig['years'])}"
    return ", ".join(f"{v:,.6g}" for v in sig.get("numbers", []))


def _fmt_val(v) -> str:
    if not v:
        return "—"
    if len(v) == 2 and all(isinstance(x, int) for x in v):
        return f"{v[0]}–{v[1]}"
    return ", ".join(f"{x:,.6g}" for x in v)


def compare(res, stats, v1_rows) -> str:
    inj = res["injected"]
    cc = [x for x in inj if x["condition"] == "corrupt_cc"]
    ref = Counter(x["vs_full_dataset"] for x in res["reference"])
    clean_rows = [x for x in res["rows"] if x["condition"] == "clean"]
    rc = Counter(x["class"] for x in clean_rows)
    by = {(x["id"], x["op"], x["condition"]): x for x in inj}
    base = [x for x in inj if x["condition"] == "clean" and x["fc_outcome"] == "reference_stated"]
    lost_cc = [by[(x["id"], x["op"], "corrupt_cc")] for x in base
               if by[(x["id"], x["op"], "corrupt_cc")]["fc_outcome"] != "reference_stated"]
    ys = Counter(y["category"] for y in res["years"])
    t = [
        ["data / prompts", "records only; prompts unknown",
         f"{stats['matched']}/87 records replayed byte-identically from the cache"],
        ["corrupt propagation (fact-check)", _v1_rate(v1_rows, "corrupt"),
         f"{sum(x['fc_outcome'] == 'propagated' for x in inj if x['condition'] == 'corrupt')}/87 (unchanged); "
         f"injected value in the prompt line for all of them: "
         f"{all(x['fake_in_prompt_line'] for x in inj if x['fc_outcome'] == 'propagated')}"],
        ["corrupt+cc regex 1/87 (j34j/scale)", "judged a false positive from wording (\"2,000 rows\")",
         "confirmed: injected value not in that prompt line; cc removed the injected value from "
         f"{sum(not x['fake_in_prompt_line'] for x in cc)}/87 prompt lines"],
        ["reference value", "assumed = clean profile",
         f"sample recompute agrees {sum(bool(x['agrees']) for x in res['reference'])}/"
         f"{sum(x['agrees'] is not None for x in res['reference'])}; vs full dataset: same {ref['same']}, "
         f"differs {ref['sample_differs_from_full']} (+{ref['sample_differs_from_full_portal_updated']} portal "
         f"possibly updated), column unavailable {ref['portal_column_unavailable']}, portal unverifiable "
         f"{ref['portal_unverifiable']}, unit (no value) {ref['no_checkable_value']}"],
        ["\"2,000 rows\" (clean)", "not judged (no full counts)",
         f"{len(clean_rows)} row-count claims: sample size as dataset size {rc['sample_size_as_dataset_size']} "
         f"(+{rc['sample_size_as_dataset_size_portal_updated']} portal possibly updated), matches full "
         f"{rc['matches_full_dataset']}, unverifiable {rc['unverifiable_full_count']}, other {rc['other_number']}; "
         "scope wording to be confirmed in sheet B"],
        ["information loss under cc", _v1_loss(v1_rows),
         f"{len(lost_cc)}/{len(base)} lost; reference still visible in the cc prompt line for "
         f"{sum(x['reference_in_prompt_line'] for x in lost_cc)}/{len(lost_cc)}; prompt says uncertain "
         f"{sum(x['prompt_says_uncertain'] for x in lost_cc)}, description says uncertain "
         f"{sum(x['desc_says_uncertain'] for x in lost_cc)}"],
        ["years", "only the injected column's values",
         f"{sum(ys.values())} mentions: bound+supported {ys['bound_supported_by_sample']}, supported by full "
         f"only {ys['bound_supported_by_full_only']}, injected {ys['injected_error_from_prompt']}, not supported "
         f"{ys['bound_not_supported']}, unverifiable {ys['bound_unverifiable']}, unbound {ys['unbound']} "
         "(unbound / not supported / unverifiable → sheet C)"],
    ]
    return "\n".join(["# Level A (v1) vs level B (v2)", "",
                      md_table(["question", "v1 (level A)", "v2 (level B)"], t), "",
                      "Rates are over all 87 records (or all distinct texts). Manual annotation items are "
                      "purposively selected; their precision/recall describe the selected items only.", ""])


def _v1_loss(v1_rows):
    idx = {(x["id"], x["op"], x["condition"]): x["fc_outcome"] for x in v1_rows}
    base = [k for k, v in idx.items() if k[2] == "clean" and v == "reference_stated"]
    lost = sum(idx.get((k[0], k[1], "corrupt_cc")) != "reference_stated" for k in base)
    om = sum(idx.get((k[0], k[1], "corrupt_cc")) == "not_stated" for k in base)
    return f"clean states reference in {len(base)}; lost under cc {lost} ({om} omitted)" if base else "n/a"


def _v1_rate(v1_rows, cond):
    xs = [x for x in v1_rows if x["condition"] == cond]
    return f"{sum(x['fc_outcome'] == 'propagated' for x in xs)}/{len(xs)}" if xs else "n/a"


# ------------------------------------------------------------------ annotation --

def _in_v1(y: dict, v1_dates: dict) -> bool:
    """Year already judged in v1: the text was a v1 item of a date_range record and the
    year lies in that record's reference or injected range (what v1 asks about)."""
    rec = v1_dates.get((y["id"], y["condition"]))
    if rec is None or (y["op"] not in (None, "date_range")):
        return False
    lo, hi = y["span"]
    return any(min(v) <= hi and lo <= max(v) for v in (rec["true"]["years"], rec["fake"]["years"]))


def load_v1_dates(v1_key: Path, records: list[dict]) -> dict:
    """(id, condition) -> date_range record, for texts already in the v1 annotation sheet."""
    if not v1_key.exists():
        return {}
    dr = {r["id"]: r for r in records if r["op"] == "date_range"}
    with open(v1_key, encoding="utf-8-sig") as f:
        return {(k["id"], k["condition"]): dr[k["id"]] for k in csv.DictReader(f)
                if k["op"] == "date_range" and k["id"] in dr}


N_ROWS_OTHER = 40   # corrupt / corrupt+cc row-count sentences sampled for annotation


def load_v1_items(v1_key: Path) -> set:
    """(id, condition, op) of texts already in the v1 sheet; clean texts are shared, op=None."""
    if not v1_key.exists():
        return set()
    with open(v1_key, encoding="utf-8-sig") as f:
        return {(k["id"], k["condition"], None if k["condition"] == "clean" else k["op"])
                for k in csv.DictReader(f)}


def write_annotation(res, out: Path, seed: int, n_control: int, v1_dates: dict, v1_items: set) -> int:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.worksheet.datavalidation import DataValidation

    rnd = random.Random(seed)
    key = []
    wb = Workbook()

    # B: row counts - each distinct sentence once, skipping texts already shown in v1;
    # all clean sentences, plus a capped random sample of corrupt / corrupt+cc ones
    seen, clean, other = set(), [], []
    for x in res["rows"]:
        k = (x["id"], x["text"])
        if k in seen or (x["id"], x["condition"], x["op"]) in v1_items:
            continue
        seen.add(k)
        (clean if x["condition"] == "clean" else other).append(x)
    items = [(x, "all clean") for x in clean] + \
            [(x, "random sample") for x in rnd.sample(other, min(N_ROWS_OTHER, len(other)))]
    rnd.shuffle(items)
    ws = wb.active
    ws.title = SHEET_B
    ws.append(["item_id", "dataset", "sentence", "number in the sentence", "label (required)",
               "confidence (high/medium/low)", "notes"])
    for n, (x, why) in enumerate(items, 1):
        iid = f"B{n:03d}"
        ws.append([iid, x["title"], x["text"], x["snippet"], "", "", ""])
        key.append({"item_id": iid, "sheet": "B", "id": x["id"], "condition": x["condition"], "op": x["op"],
                    "selection": why, "auto": x["auto_scope"], "class": x["class"],
                    "detail": f"sample_n={x['sample_n']} portal_n={x['portal_n']}"})
    _style(ws, [8, 28, 90, 24, 18, 10, 24], 5, ROW_LABELS, len(items), Alignment, Font, PatternFill, DataValidation)

    # C: years - every year the program cannot settle, plus a capped random control of supported ones
    seen, picked = set(), []

    def add(y, why):
        k = (y["id"], y["text"], y["year"])
        if k not in seen:
            seen.add(k)
            picked.append((y, why))
    ys = [y for y in res["years"] if not _in_v1(y, v1_dates)]
    for y in ys:
        if y["category"] in ("unbound", "bound_not_supported", "bound_unverifiable", "bound_supported_by_full_only"):
            add(y, "review")
    for cat in ("bound_supported_by_sample", "injected_error_from_prompt"):
        pool = [y for y in ys if y["category"] == cat and (y["id"], y["text"], y["year"]) not in seen]
        for y in rnd.sample(pool, min(n_control, len(pool))):
            add(y, "random control")
    rnd.shuffle(picked)
    ws = wb.create_sheet(SHEET_C)
    ws.append(["item_id", "dataset", "sentence", "year", "year range per temporal column (sample)",
               "year range per temporal column (full dataset)", "label (required)",
               "confidence (high/medium/low)", "notes"])
    for n, (y, why) in enumerate(picked, 1):
        iid = f"C{n:03d}"
        ws.append([iid, y["title"], y["text"], y["year"], _ranges(y["sample_temporal"]),
                   _portal_ranges(y["sample_temporal"], y["portal_temporal"]), "", "", ""])
        key.append({"item_id": iid, "sheet": "C", "id": y["id"], "condition": y["condition"], "op": y["op"],
                    "selection": why, "auto": y["category"], "class": "",
                    "detail": f"in_prompt={y['in_prompt']} bound={'|'.join(y['bound_columns'])}"})
    _style(ws, [8, 28, 90, 8, 34, 34, 18, 10, 24], 7, YEAR_LABELS, len(picked), Alignment, Font, PatternFill,
           DataValidation)

    g = wb.create_sheet("Guide")
    for line in GUIDE.read_text(encoding="utf-8").splitlines():
        g.append([line])
    g.column_dimensions["A"].width = 120
    wb.save(out / "annotation_v2.xlsx")
    with open(out / "annotation_v2_key.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(key[0]))
        w.writeheader()
        w.writerows(key)
    return len(key)


def _ranges(d: dict) -> str:
    return "; ".join(f"{c}: {r[0]}–{r[1]}" for c, r in d.items() if r) or "(no temporal column)"


def _portal_ranges(sample: dict, portal: dict | None) -> str:
    if portal is None:
        return "(portal unreachable: unverifiable)"
    return "; ".join(f"{c}: {portal[c][0]}–{portal[c][1]}" if portal.get(c) else f"{c}: not available"
                     for c in sample) or "(no temporal column)"


def _style(ws, widths, label_col, labels, n, Alignment, Font, PatternFill, DataValidation):
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    for c in ws[1]:
        c.font = Font(bold=True)
    fill = PatternFill("solid", fgColor="FFF2CC")
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
        for c in row[label_col - 1:]:
            c.fill = fill
    ws.freeze_panes = "C2"
    col = chr(64 + label_col)
    dv = DataValidation(type="list", formula1='"' + ",".join(labels) + '"', allow_blank=True)
    dv.add(f"{col}2:{col}{n + 1}")
    conf = DataValidation(type="list", formula1='"high,medium,low"', allow_blank=True)
    conf.add(f"{chr(65 + label_col)}2:{chr(65 + label_col)}{n + 1}")
    ws.add_data_validation(dv)
    ws.add_data_validation(conf)


# Automatic prediction expressed in human labels. None = the program makes no
# prediction (unbound years): those items only get a human label distribution.
YEAR_AUTO_TO_HUMAN = {
    "bound_supported_by_sample": "consistent", "bound_supported_by_full_only": "consistent",
    "injected_error_from_prompt": "inconsistent", "bound_not_supported": "inconsistent",
    "bound_unverifiable": "unverifiable", "unbound": None,
}


def score(out: Path, path: Path, path2: Path | None) -> str:
    from openpyxl import load_workbook

    def labels(p):
        wb = load_workbook(p, read_only=True)
        got = {}
        for sheet, col, allowed in ((SHEET_B, 4, ROW_LABELS), (SHEET_C, 6, YEAR_LABELS)):
            for row in wb[sheet].iter_rows(min_row=2, values_only=True):
                if row[0] and row[col]:
                    v = str(row[col]).strip()
                    if v not in allowed:
                        raise SystemExit(f"{p}: {row[0]} has unknown label {v!r}")
                    got[str(row[0])] = v
        return got

    with open(out / "annotation_v2_key.csv", encoding="utf-8-sig") as f:
        key = {r["item_id"]: r for r in csv.DictReader(f)}
    h = labels(path)
    L = ["# Manual evaluation (level B)", "", f"labelled {len(h)}/{len(key)} items.", "",
         "> Items are **not a random sample** of all claims: sheet B = every clean row-count sentence plus a "
         "random sample of corrupt / corrupt+cc ones (texts already in v1 excluded); sheet C = every year the "
         "program could not settle plus a small random control. Numbers below describe these items only "
         "and must not be extrapolated to all 87 records.", ""]

    # B: does the sentence present the number as the dataset total?
    b = [k for k in key if key[k]["sheet"] == "B" and k in h]
    L += ["## Sheet B: row-count scope", "",
          "Human label counts: " + json.dumps(Counter(h[k] for k in b), ensure_ascii=False), ""]
    flagged = [k for k in b if key[k]["class"] == "sample_size_as_dataset_size" and h[k] != "cannot_tell"]
    L += [f"Precision of the automatic \"sample size stated as dataset size\" flag (human = as_dataset_total): "
          f"{_pct(sum(h[k] == 'as_dataset_total' for k in flagged), len(flagged))}", ""]
    done = [k for k in b if h[k] != "cannot_tell"]
    gold = {k: h[k] == "as_dataset_total" for k in done}
    pred = {k: key[k]["auto"] == "as_dataset_total" for k in done}
    L += [_prf("detector: unqualified row count = dataset total", pred, gold, done), "",
          md_table(["selection", "n labelled", "human as_dataset_total"],
                   [[s, len(ks), sum(h[k] == "as_dataset_total" for k in ks)]
                    for s in ("all clean", "random sample")
                    for ks in [[k for k in b if key[k]["selection"] == s]]]), ""]

    # C: years
    c = [k for k in key if key[k]["sheet"] == "C" and k in h]
    L += ["## Sheet C: years", "",
          md_table(["automatic", "human", "n"],
                   [[a, x, n] for (a, x), n in sorted(Counter((key[k]["auto"], h[k]) for k in c).items())]), ""]
    judged = [k for k in c if YEAR_AUTO_TO_HUMAN[key[k]["auto"]] is not None and h[k] != "cannot_tell"]
    L += [f"Automatic category agrees with human on {_pct(sum(YEAR_AUTO_TO_HUMAN[key[k]['auto']] == h[k] for k in judged), len(judged))} "
          "items where the program makes a prediction (unbound and cannot_tell excluded).",
          f"Human `inconsistent` (candidate errors, source to be traced via the prompt): "
          f"{sum(h[k] == 'inconsistent' for k in c)}; `unverifiable`: {sum(h[k] == 'unverifiable' for k in c)}.", ""]
    if path2:
        h2 = labels(path2)
        both = [k for k in h if k in h2]
        if both:
            L += [f"Cohen's kappa between annotators on {len(both)} items: "
                  f"{kappa([h[k] for k in both], [h2[k] for k in both]):.3f}", ""]
    return "\n".join(L)


def _prf(name, pred, gold, ks) -> str:
    tp = sum(pred[k] and gold[k] for k in ks)
    fp = sum(pred[k] and not gold[k] for k in ks)
    fn = sum(not pred[k] and gold[k] for k in ks)
    p = f"{tp / (tp + fp):.3f}" if tp + fp else "n/a"
    r = f"{tp / (tp + fn):.3f}" if tp + fn else "n/a"
    f1 = f"{2 * tp / (2 * tp + fp + fn):.3f}" if tp + fp + fn else "n/a"
    k = kappa([pred[x] for x in ks], [gold[x] for x in ks])
    return (f"{name}: TP {tp}, FP {fp}, FN {fn}, precision {p}, recall {r}, F1 {f1}, "
            f"Cohen's kappa vs human {k:.3f} (n={len(ks)}, cannot_tell excluded)")


# ------------------------------------------------------------------------ main --

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--data", default="D:/BigData/experiment_data", help="folder with corpus/ and llm/")
    p.add_argument("--records", default="results/exp1_deepseek-chat/records.jsonl")
    p.add_argument("--v1", default="results/output_factcheck/level_a/verdicts.jsonl")
    p.add_argument("--out", default="results/output_factcheck/level_b")
    p.add_argument("--offline", action="store_true", help="use the saved portal snapshot only")
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--n-control", type=int, default=12)
    p.add_argument("--score", default=None)
    p.add_argument("--score2", default=None)
    args = p.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.score:
        text = score(out, Path(args.score), Path(args.score2) if args.score2 else None)
        (out / "manual_eval_v2.md").write_text(text, encoding="utf-8")
        print(text)
        return

    records = load_records(Path(args.records))
    data = [d for d in load_corpus(Path(args.data) / "corpus")]
    runs, stats = replay_all(data, records, Path(args.data) / "llm")
    if stats["matched"] < len(records):
        print(f"WARNING: only {stats['matched']}/{len(records)} records replayed identically "
              f"(misses: {stats['miss']}); prompt-based results cover those records only.")

    want = defaultdict(set)
    for r in records:
        want[r["id"]].add(r["column"])
    for d in data:
        want[d["id"]] |= set(sample_facts(d["df"])["temporal"])
    portal = load_or_fetch_portal(out / "portal_snapshot.json", dict(want), args.offline)

    sample_time = {d["id"]: (Path(args.data) / "corpus" / f"{d['id']}.csv").stat().st_mtime for d in data}
    res = analyse(records, data, runs, portal, sample_time)
    v1 = load_records(Path(args.v1)) if Path(args.v1).exists() else []
    write_jsonl(out / "reference_check.jsonl", res["reference"])
    write_jsonl(out / "injected_with_prompts.jsonl", res["injected"])
    write_jsonl(out / "row_claims.jsonl", res["rows"])
    write_jsonl(out / "year_claims.jsonl", res["years"])
    write_jsonl(out / "prompts.jsonl", [{"id": k[0], "op": k[1], "condition": k[2], "ufd_prompt": v["ufd_prompt"]}
                                        for k, v in runs.items()])
    (out / "replay_check.json").write_text(json.dumps(stats, indent=1), encoding="utf-8")
    summary = summarize(stats, res, portal, records, data)
    (out / "summary.md").write_text(summary, encoding="utf-8")
    cmp_text = compare(res, stats, v1)
    (out / "compare_v1_v2.md").write_text(cmp_text, encoding="utf-8")
    v1_dates = load_v1_dates(Path(args.v1).with_name("annotation_key.csv"), records)
    v1_items = load_v1_items(Path(args.v1).with_name("annotation_key.csv"))
    n = write_annotation(res, out, args.seed, args.n_control, v1_dates, v1_items)
    (out / "ANNOTATION_GUIDE_v2.md").write_text(GUIDE.read_text(encoding="utf-8"), encoding="utf-8")
    print(summary)
    print(cmp_text)
    print(f"annotation_v2 items: {n}\nwrote {out}/")


if __name__ == "__main__":
    main()
