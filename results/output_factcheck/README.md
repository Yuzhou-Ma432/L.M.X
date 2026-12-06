# Output fact-checking module

**Author:** Yuzhou Ma (ym3725) · part of L.M.X, an NYU Big Data project that extends AutoDDG.
**Report for integration:** [`factcheck_report.md`](factcheck_report.md) (about 3 pages).
**Full technical record:** [`factcheck_final_summary.md`](factcheck_final_summary.md).

This module checks the dataset descriptions that DeepSeek wrote in the team's exp1: 87 profiler-error
injections, 3 conditions each, 261 descriptions. It never modifies the teammates' code or data.

## Two research directions

1. **Column-aware fact-checking.**
   - Detects whether an injected profile error reaches the description, counting a value only when it is stated
     next to the injected column.
   - Compared with exp1's regex probe.
   - Measures the information lost under cross-check.
   - Evaluated on 59 manually labelled items.
2. **Row count verification.**
   - Compares the row counts stated in descriptions with the 2,000-row sample and with the full NYC Open Data
     dataset.
   - Evaluated on 52 manually labelled items.

**Supplementary.**
- Year check: 40 labelled items.
- Auxiliary validation: cache replay of the exact prompts, recomputation of the reference values from the
  sample, and portal update times.

All 151 manual labels are kept: one single human annotator, every label manually reviewed.

## Files

```
robustddg/factcheck_level_a.py   column-aware fact-check (check_text)
robustddg/factcheck_level_b.py   row-count, portal-snapshot and year functions
robustddg/factcheck_replay.py    cache-only replay of exp1 (never calls an API)
experiments/factcheck_exp1.py    level A runner + --score
experiments/factcheck_levelb.py  level B runner + --score
experiments/factcheck_*annotation_guide.md   labelling guides
tests/test_factcheck_level_{a,b}.py          19 offline tests
results/output_factcheck/
  factcheck_report.md, factcheck_final_summary.md, README.md
  level_a/  annotation.xlsx (59 labels), annotation_key.csv, manual_eval.md, summary.md, verdicts.jsonl
  level_b/  annotation_v2.xlsx (52 + 40 labels), annotation_v2_key.csv, manual_eval_v2.md, summary.md,
            row_claims.jsonl, portal_snapshot.json, injected_with_prompts.jsonl
```

## Environment

- Tested with Python 3.11.5, pandas 2.2.3, numpy 2.0.2 and openpyxl 3.1.5.
- Cache replay is byte-identical only with pandas 2.2.x; with 2.0.3, 68/87 records match.
- No paid API is called.

## Reproduce

```
python -m pytest -q tests/test_factcheck_level_a.py tests/test_factcheck_level_b.py
python -m experiments.factcheck_exp1  --score results/output_factcheck/level_a/annotation.xlsx
python -m experiments.factcheck_levelb --score results/output_factcheck/level_b/annotation_v2.xlsx
```

**Regenerating the automatic outputs**

> **Always use a new output directory.** A normal run rewrites `annotation*.xlsx` and its key in its `--out`
> folder, which would overwrite the final manual labels.

Level B needs the local exp1 corpus and LLM cache (`<data>/corpus`, `<data>/llm`, not in the repository). With
`--offline` it reads the portal snapshot from its own `--out` folder, so copy the snapshot there first:

```
python -m experiments.factcheck_exp1 --out <new>/level_a
mkdir -p <new>/level_b
cp results/output_factcheck/level_b/portal_snapshot.json <new>/level_b/
python -m experiments.factcheck_levelb --offline --data <data> --v1 <new>/level_a/verdicts.jsonl --out <new>/level_b
```

**Removed auxiliary outputs**

The following files were removed to keep the module small:
- `level_a/ANNOTATION_GUIDE.md` and `level_b/ANNOTATION_GUIDE_v2.md`: copies of the guides in `experiments/`;
- `level_b/compare_v1_v2.md`;
- `level_b/replay_check.json`;
- `level_b/reference_check.jsonl`;
- `level_b/year_claims.jsonl`.

Their aggregated numbers remain in `level_b/summary.md`. The regeneration above writes all of them again.

To restore the committed versions:

```
git restore --source=b0d8d4b -- results/output_factcheck/level_b/year_claims.jsonl   # one file
git show b0d8d4b:results/output_factcheck/level_b/compare_v1_v2.md                     # view only
```

`level_b/summary.md` still refers to `compare_v1_v2.md`. It is left unchanged because it is program output.

The "Guide" sheet inside the two xlsx files shows older scoring paths. The xlsx files are kept byte-identical, so
use the commands above instead.

`level_b/prompts.jsonl` (the full prompts) is written by Level B runs but is git-ignored and never committed.
