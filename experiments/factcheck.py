"""Fact-check exp1's generated descriptions (no LLM calls).

    python -m experiments.factcheck detect                    # regex vs column-aware check, info loss
    python -m experiments.factcheck evidence --data DIR       # prompts, row counts, years (needs DIR/corpus, DIR/llm)
    python -m experiments.factcheck score                     # automatic methods vs the manual labels

`detect` and `score` need only files in the repository. `evidence` replays exp1
from its local LLM cache and rewrites the automatic files in level_b/
(row_claims.jsonl, injected_with_prompts.jsonl, and the git-ignored
prompts.jsonl); the annotation sheets and keys are only ever read.
"""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from robustddg.factcheck import OUTCOMES, check_text
from robustddg.factcheck_evidence import (CacheMiss, CacheOnlyLLM, classify_row_claim, column_line, load_corpus,
                                          replay_dataset, row_claims, sample_facts, year_claims)
from robustddg.inject_errors import present

from .common import md_table

RECORDS = Path("results/exp1_deepseek-chat/records.jsonl")
OUT = Path("results/output_factcheck")
CONDS = ("clean", "corrupt", "corrupt_cc")
OPS = ("date_range", "scale", "unit", "type")


def load_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def rate(xs) -> str:
    xs = [bool(x) for x in xs]
    return f"{sum(xs)}/{len(xs)} ({sum(xs) / len(xs):.1%})" if xs else "-"


def regex_propagated(r: dict, cond: str) -> bool:
    """exp1's definition: injected value in the text and not in the clean text."""
    return bool(r[f"{cond}_ufd_fake"]) and (cond == "clean" or not r["clean_ufd_fake"])


def outcomes(records: list[dict]) -> dict[tuple, str]:
    return {(r["id"], r["op"], c): check_text(r[f"{c}_ufd"], r).outcome for r in records for c in CONDS}


# ------------------------------------------------------------------- detect --

def detect(records: list[dict]) -> None:
    fc = outcomes(records)
    t = []
    for op in OPS + ("ALL",):
        rs = [r for r in records if op in ("ALL", r["op"])]
        t.append([op, len(rs)] + [rate(f(r, c) for r in rs) for c in CONDS for f in (
            regex_propagated, lambda r, c: fc[(r["id"], r["op"], c)] == "propagated")])
    print("## Detected propagation (regex = exp1 definition; clean = false alarms)\n")
    print(md_table(["op", "n", "clean regex", "clean fact-check", "corrupt regex", "corrupt fact-check",
                    "cc regex", "cc fact-check"], t))

    dis = [[c, r["op"], r["id"], r["column"], "regex only" if r[f"{c}_ufd_fake"] else "fact-check only"]
           for r in records for c in CONDS
           if bool(r[f"{c}_ufd_fake"]) != (fc[(r["id"], r["op"], c)] == "propagated")]
    print("\n## Texts where the methods disagree (regex = injected value anywhere in the text)\n")
    print(md_table(["condition", "op", "dataset", "column", "fires"], dis) if dis else "None.")

    t = []
    for op in OPS + ("ALL",):
        base = [r for r in records if op in ("ALL", r["op"])
                and fc[(r["id"], r["op"], "clean")] == "reference_stated"]
        t.append([op, len(base)] + [sum(fc[(r["id"], r["op"], c)] != "reference_stated" for r in base)
                                    for c in ("corrupt", "corrupt_cc")])
    print("\n## Information completeness (automatic): reference stated in the clean text, then lost\n")
    print(md_table(["op", "base", "not stated in corrupt", "not stated in corrupt+cc"], t))
    n = Counter(o for o in fc.values())
    print("\nOutcomes over all texts: " + ", ".join(f"{o} {n[o]}" for o in OUTCOMES))


# ----------------------------------------------------------------- evidence --

def evidence(records: list[dict], data_dir: Path, out: Path) -> None:
    portal = json.loads((out / "level_b" / "portal_snapshot.json").read_text(encoding="utf-8"))["datasets"]
    data = load_corpus(data_dir / "corpus")
    llm = CacheOnlyLLM(data_dir / "llm")
    by = {(r["id"], r["op"]): r for r in records}
    runs, problems = {}, []
    for d in data:
        try:
            rep = replay_dataset(d, llm)
        except CacheMiss:
            problems.append(f"{d['id']}: cache miss")
            continue
        for op, o in rep["ops"].items():
            r = by.get((d["id"], op))
            same = r is not None and all(o["injection"][k] == r[k] for k in ("column", "field", "fake", "true", "detail"))
            texts = {"clean": rep["clean"], "corrupt": o["corrupt"], "corrupt_cc": o["corrupt_cc"]}
            if same and all(x[k] == r[f"{c}_{k}"] for c, x in texts.items() for k in ("ufd", "sfd")):
                runs.update({(d["id"], op, c): x for c, x in texts.items()})
            else:
                problems.append(f"{d['id']}/{op}: replay differs from the record")
    matched = len(runs) // 3
    print(f"Replayed from cache: {matched}/{len(records)} records with identical injections and texts")
    if problems:
        print("WARNING: " + "; ".join(problems) + " (pandas 2.2.x is needed for identical replay)")

    # injected column: what was in its prompt line?
    injected = []
    for r in records:
        for c in CONDS:
            if (r["id"], r["op"], c) not in runs:
                continue
            line = column_line(runs[(r["id"], r["op"], c)]["profile_text"], r["column"])
            # unit: only the "Unit ..." part (a "%" unit pattern would match "Missing values: 0.0%")
            probe = (line[line.find("Unit"):] if "Unit" in line else "") if r["op"] == "unit" else line
            injected.append({"id": r["id"], "op": r["op"], "column": r["column"], "condition": c,
                             "fc_outcome": check_text(r[f"{c}_ufd"], r).outcome,
                             "regex_fake": r[f"{c}_ufd_fake"],
                             "fake_in_prompt_line": present(probe, r["fake"]) if c != "clean" else False,
                             "reference_in_prompt_line": present(probe, r["true"]), "prompt_line": line})

    # row counts and years, once per distinct text (the clean text is shared by a dataset's records)
    rows, years = [], []
    for d in data:
        i, p = d["id"], portal.get(d["id"], {})
        facts = sample_facts(d["df"])
        upd, mtime = p.get("rows_updated_at"), (data_dir / "corpus" / f"{i}.csv").stat().st_mtime
        status = {"unverifiable": p.get("unverifiable") or (None if p else "not in portal snapshot"),
                  "portal_updated_utc": _utc(upd), "sample_time_est_utc": _utc(mtime),
                  "portal_updated_after_est_sample": bool(upd and upd > mtime)}
        portal_n = None if status["unverifiable"] else p.get("n_rows")
        portal_years = (None if status["unverifiable"] else
                        {c: v["years"] for c, v in p["columns"].items() if v.get("years")})
        texts = {}
        for r in (r for r in records if r["id"] == i):
            for c in CONDS:
                if (i, r["op"], c) in runs:
                    texts.setdefault((c if c == "clean" else f"{c}:{r['op']}", r[f"{c}_ufd"]), (r, c))
        for (_, text), (r, c) in texts.items():
            prompt = runs[(i, r["op"], c)]["ufd_prompt"]
            op = None if c == "clean" else r["op"]
            for rc in row_claims(text, facts["n_rows"]):
                rows.append({"id": i, "title": d["title"], "condition": c, "op": op, **rc,
                             "sample_n": facts["n_rows"], "portal_n": portal_n,
                             "rows_in_prompt": f"Rows: {facts['n_rows']}." in prompt,
                             "auto_scope": "as_sample" if rc["qualified"] else "as_dataset_total",
                             "class": classify_row_claim(rc["value"], rc["qualified"], facts["n_rows"], portal_n,
                                                         status["portal_updated_after_est_sample"]),
                             **status})
            inj = (r["column"], r["fake"]["years"]) if c != "clean" and r["op"] == "date_range" else None
            years += year_claims(text, prompt, facts["temporal"], portal_years, inj)

    write_jsonl(out / "level_b" / "injected_with_prompts.jsonl", injected)
    write_jsonl(out / "level_b" / "row_claims.jsonl", rows)
    write_jsonl(out / "level_b" / "prompts.jsonl", [{"id": k[0], "op": k[1], "condition": k[2],
                                                     "ufd_prompt": v["ufd_prompt"]} for k, v in runs.items()])

    prop = [x for x in injected if x["fc_outcome"] == "propagated"]
    print(f"\n## Injected column vs its prompt line\n\nfact-check 'propagated': {len(prop)}, injected value in "
          f"the prompt line for {sum(x['fake_in_prompt_line'] for x in prop)}")
    for x in injected:
        if x["condition"] == "corrupt_cc" and x["regex_fake"]:
            print(f"cc regex hit {x['id']}/{x['op']}: injected value in prompt line = {x['fake_in_prompt_line']}")
    base = {(x["id"], x["op"]) for x in injected if x["condition"] == "clean" and x["fc_outcome"] == "reference_stated"}
    lost = [x for x in injected if x["condition"] == "corrupt_cc" and (x["id"], x["op"]) in base
            and x["fc_outcome"] != "reference_stated"]
    print(f"cc texts that lost the reference: {len(lost)}; reference still in the prompt line: "
          f"{sum(x['reference_in_prompt_line'] for x in lost)}")

    t = [[c, sum(x["condition"] == c for x in rows)] +
         [sum(x["condition"] == c and x["class"] == k for x in rows) for k in ROW_CLASSES] for c in CONDS]
    conf = [x for x in rows if x["class"] == "sample_size_as_dataset_size"]
    print("\n## Row-count claims\n")
    print(md_table(["condition", "claims"] + list(ROW_CLASSES), t))
    print(f"\nSample size presented as the dataset size (portal larger, not updated): {len(conf)} claims from "
          f"{len({x['id'] for x in conf})} datasets; qualified as a sample: "
          f"{sum(x['qualified'] for x in rows)}/{len(rows)}; `Rows: N.` in the prompt: "
          f"{sum(x['rows_in_prompt'] for x in rows)}/{len(rows)}")

    cats = Counter(y["category"] for y in years)
    print(f"\n## Years\n\n{len(years)} mentions, {sum(y['in_prompt'] for y in years)} appear in the prompt; "
          + ", ".join(f"{k} {v}" for k, v in sorted(cats.items())))


ROW_CLASSES = ("sample_size_as_dataset_size", "sample_size_as_dataset_size_portal_updated",
               "sample_size_qualified", "matches_full_dataset", "unverifiable_full_count", "other_number")


def _utc(ts: float | None) -> str | None:
    from datetime import datetime, timezone
    return datetime.fromtimestamp(ts, timezone.utc).isoformat() if ts else None


# -------------------------------------------------------------------- score --

def kappa(a: list, b: list) -> float:
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n / n
    return (po - pe) / (1 - pe) if pe < 1 else 1.0


def prf(name: str, pred: dict, gold: dict) -> list:
    tp = sum(pred[k] and gold[k] for k in gold)
    fp = sum(pred[k] and not gold[k] for k in gold)
    fn = sum(not pred[k] and gold[k] for k in gold)
    f = lambda a, b: f"{a / b:.3f}" if b else "n/a"
    return [name, len(gold), tp, fp, fn, len(gold) - tp - fp - fn, f(tp, tp + fp), f(tp, tp + fn),
            f(2 * tp, 2 * tp + fp + fn), f"{kappa([pred[k] for k in gold], [gold[k] for k in gold]):.3f}"]


def read_labels(path: Path, sheets: dict[str, int]) -> dict[str, str]:
    from openpyxl import load_workbook
    wb = load_workbook(path, read_only=True)
    return {str(row[0]): str(row[col]).strip() for sheet, col in sheets.items()
            for row in wb[sheet].iter_rows(min_row=2, values_only=True) if row[0] and row[col]}


def read_key(path: Path) -> dict[str, dict]:
    with open(path, encoding="utf-8-sig") as f:
        return {r["item_id"]: r for r in csv.DictReader(f)}


HEAD = ["method", "n", "TP", "FP", "FN", "TN", "precision", "recall", "F1", "kappa vs human"]
# automatic year category -> human label (None: no prediction for unbound years)
YEAR_AUTO = {"bound_supported_by_sample": "consistent", "bound_supported_by_full_only": "consistent",
             "injected_error_from_prompt": "inconsistent", "bound_not_supported": "inconsistent",
             "bound_unverifiable": "unverifiable", "unbound": None}


def score(records: list[dict], out: Path) -> None:
    # propagation sheet (level_a): human injected/both = propagated
    key = read_key(out / "level_a" / "annotation_key.csv")
    h = read_labels(out / "level_a" / "annotation.xlsx", {"Annotation": 7})
    rec = {(r["id"], r["op"]): r for r in records}
    print(f"## Propagation labels ({len(h)} items): " + json.dumps(Counter(h.values())))
    methods = {"regex, injected value anywhere in text": lambda k: key[k]["regex_fake"] == "True",
               "regex, exp1 definition": lambda k: regex_propagated(rec[(key[k]["id"], key[k]["op"])],
                                                                    key[k]["condition"]),
               "column-aware fact-check": lambda k: key[k]["fc_outcome"] == "propagated"}
    for title, keep in (("all labelled texts", lambda k: True),
                        ("exp1 scope: corrupt and corrupt+cc texts", lambda k: key[k]["condition"] != "clean")):
        gold = {k: h[k] in ("injected", "both") for k in key if h[k] != "cannot_tell" and keep(k)}
        print(f"\n{title} (cannot_tell excluded)\n")
        print(md_table(HEAD, [prf(m, {k: f(k) for k in gold}, gold) for m, f in methods.items()]))

    # information completeness: records whose clean text states the reference (automatic base)
    fc = outcomes(records)
    base = [r for r in records if fc[(r["id"], r["op"], "clean")] == "reference_stated"]
    item = {(v["id"], v["op"], v["condition"]): k for k, v in key.items()}
    print(f"\n## Information completeness: reference not stated, of {len(base)} base records\n")
    t = []
    for c in ("corrupt", "corrupt_cc"):
        labels = [h.get(item.get((r["id"], r["op"], c))) for r in base]
        t.append([c, sum(fc[(r["id"], r["op"], c)] != "reference_stated" for r in base),
                  f"{sum(x is not None for x in labels)}/{len(base)}",
                  sum(x not in ("reference", "both") for x in labels if x is not None)])
    print(md_table(["condition", "automatic", "manually labelled", "manual"], t))

    # row-count and year sheets (level_b)
    key = read_key(out / "level_b" / "annotation_v2_key.csv")
    h = read_labels(out / "level_b" / "annotation_v2.xlsx", {"B_row_counts": 4, "C_years": 6})
    b = [k for k in key if key[k]["sheet"] == "B"]
    flagged = [k for k in b if key[k]["class"] == "sample_size_as_dataset_size" and h[k] != "cannot_tell"]
    gold = {k: h[k] == "as_dataset_total" for k in b if h[k] != "cannot_tell"}
    print(f"\n## Row-count sentences ({len(b)} items): " + json.dumps(Counter(h[k] for k in b)))
    print(f"\n'sample size as dataset size' flags confirmed as dataset totals: "
          f"{sum(h[k] == 'as_dataset_total' for k in flagged)}/{len(flagged)}\n")
    print(md_table(HEAD, [prf("unqualified row count = dataset total",
                              {k: key[k]["auto"] == "as_dataset_total" for k in gold}, gold)]))
    c = [k for k in key if key[k]["sheet"] == "C"]
    judged = [k for k in c if YEAR_AUTO[key[k]["auto"]] and h[k] != "cannot_tell"]
    print(f"\n## Years ({len(c)} items): " + json.dumps(Counter(h[k] for k in c)))
    print(f"automatic category agrees with the human label on "
          f"{sum(YEAR_AUTO[key[k]['auto']] == h[k] for k in judged)}/{len(judged)} predicted items")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("step", choices=("detect", "evidence", "score"))
    p.add_argument("--records", type=Path, default=RECORDS)
    p.add_argument("--out", type=Path, default=OUT, help="results/output_factcheck (snapshot, sheets, outputs)")
    p.add_argument("--data", type=Path, default=Path("D:/BigData/experiment_data"),
                   help="local exp1 data: corpus/ and llm/ (evidence only)")
    args = p.parse_args()
    records = load_jsonl(args.records)
    if args.step == "detect":
        detect(records)
    elif args.step == "evidence":
        evidence(records, args.data, args.out)
    else:
        score(records, args.out)


if __name__ == "__main__":
    main()
