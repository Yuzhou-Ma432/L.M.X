# Output fact-checking module

**Author:** Yuzhou Ma (ym3725)
**Part of:** L.M.X — NYU Big Data project extending AutoDDG

This module is the author's individual contribution: **output fact-checking and manual evaluation** of the
dataset descriptions that DeepSeek generated in the team's exp1 (profiler error propagation, 25 NYC Open Data
datasets, 87 error injections, 3 conditions each).

Other parts of the project were built by teammates and are only *used* here, never modified:
- error injection, the profiler, the pipeline, cross-check, and the exp1 records;
- prompt-injection robustness.

## Research question

When the profile given to the LLM contains an error, does the generated description repeat it? How well can
that be detected automatically?

The module checks every description against three sources, kept strictly apart:
1. **Prompt.** The exact prompt the model saw, recovered by replaying exp1 from its LLM cache.
2. **Sample.** The 2,000-row sample the profiler used, recomputed from the raw CSV.
3. **Full dataset.** The NYC Open Data portal, recorded with its update time.

The clean-profile value is treated as a *reference*, not as ground truth. A claim whose evidence is missing is
*unverifiable*, never wrong.

Two automatic methods are compared with a manual annotation:

| method | what it checks |
|---|---|
| regex probe | exp1's original metric: the injected value appears anywhere in the description |
| column-bound fact-check | this module: the injected value is stated next to the injected column |

## Levels

- **Level A.** Column-bound claims (years and numbers next to the injected column) are compared with the
  clean-profile reference and the injected value. Each description is labelled:
  - propagated / reference stated / hedged / not stated.
- **Level B** adds four checks:
  - cache-only replay of all 87 records, with no API calls;
  - recomputation of references from the raw sample;
  - a portal snapshot of the full datasets, with portal update times;
  - checks of row-count claims and year claims, with each year bound to the column its sentence names.

## File structure

```
robustddg/
  factcheck_level_a.py     level A: sentence split, column binding, claim extraction, verdicts
  factcheck_level_b.py     level B: sample recompute, portal snapshot, row-count and year checks
  factcheck_replay.py      cache-only replay of exp1 (never calls an API)
experiments/
  factcheck_exp1.py        level A runner, annotation sheet, --score
  factcheck_levelb.py      level B runner, annotation sheet v2, --score
  factcheck_annotation_guide.md          level A labelling guide (source)
  factcheck_levelb_annotation_guide.md   level B labelling guide (source)
tests/
  test_factcheck_level_a.py   10 tests
  test_factcheck_level_b.py    9 tests
results/output_factcheck/
  README.md                    this file
  factcheck_final_summary.md   final report: method, results, disagreements, findings, limitations
  level_a/
    verdicts.jsonl             per-description verdicts (261 texts)
    summary.md                 level A results
    annotation.xlsx            final manual labels (59 items)
    annotation_key.csv         hidden key: condition, selection reason, automatic verdicts
    ANNOTATION_GUIDE.md        copy of the level A guide
    manual_eval.md             scores: human labels vs regex and fact-check
  level_b/
    replay_check.json          replay statistics (87/87 identical, 622/622 cache hits)
    portal_snapshot.json       full-dataset facts and update times from NYC Open Data
    reference_check.jsonl      reference vs sample recompute vs full dataset
    injected_with_prompts.jsonl  injected value vs the column's prompt line (line only, not full prompts)
    row_claims.jsonl           row-count claims and their classes (174)
    year_claims.jsonl          year claims, bound columns and categories (145)
    summary.md                 level B results
    compare_v1_v2.md           level A vs level B
    annotation_v2.xlsx         final manual labels (52 row-count + 40 year items)
    annotation_v2_key.csv      hidden key for annotation_v2
    ANNOTATION_GUIDE_v2.md     copy of the level B guide
    manual_eval_v2.md          scores for sheets B and C
```

`level_b/prompts.jsonl` (the full reconstructed prompts) is written by the level B runner but is never committed.
It is excluded by the local `.gitignore`.

The "Guide" sheet inside the two xlsx files still shows the scoring paths from before this folder was
reorganised. The files were deliberately left byte-identical, so use the commands below instead.

## Main results

The full details are in `factcheck_final_summary.md`.

**Automatic results, over all 87 records**
- **Replay:** 87/87 records replay byte-identically.
- **Propagation in the corrupt condition:** 7/87 (8.0%), all date-range or scale errors. The injected value was in
  the prompt line in every case.
- **Propagation with cross-check:** 0/87.
- **Information loss under cross-check:** 14/15 records lose the correct reference.
- **Reference vs data:**
  - the reference agrees with the sample recompute in 64/64 records;
  - it differs from the current full dataset in 13 records, plus 18 where the portal was possibly updated.
- **Row counts:** the prompt says `Rows: 2000.` with no sample qualifier. The sample size is presented as the
  dataset size 46 times on datasets not updated since the sample.
- **Years:** all 145 year mentions appear in the prompt.

**Manual annotation**
- One human annotator labelled 151 items, and every label was manually reviewed.
- The items were selected on purpose and are not a random sample, so the scores describe these items only.

| scope | method | precision | recall | F1 | Cohen's κ |
|---|---|---|---|---|---|
| level A propagation (n = 58) | fact-check | 1.000 | 0.875 | 0.933 | 0.923 |
| level A propagation (n = 58) | regex, exp1 definition | 0.778 | 0.875 | 0.824 | 0.793 |
| level B row-count scope (n = 51) | detector | 0.843 | 1.000 | 0.915 | — |
| level B years (n = 14 with a prediction) | year check | agreement 10/14 | | | |

**Limitations**
- There is a single annotator, so inter-annotator agreement could not be computed.
- The labels were reviewed after a first scoring round.
- Sampling was not random.
- The sample time is estimated from the corpus file modification time.
- 2 of 25 portal datasets were unreachable and are marked unverifiable.
- Known detector gaps are listed in the final summary.

## Environment

- Python 3.11 with **pandas 2.2.x** and openpyxl. The cache replays byte-identically only with pandas 2.2.x;
  with pandas 2.0.3, 68/87 records match.
- **pytest**, for the unit tests.
- **requests**, only for the first portal fetch; `--offline` reuses `portal_snapshot.json`.
- Level B regeneration needs the local exp1 corpus and LLM cache, which are not in this repository:
  - `<data>/corpus/` holds the CSVs;
  - `<data>/llm/` holds the cache;
  - the default `<data>` is `D:/BigData/experiment_data`.
- No paid API is called at any step.

## Reproduce

All commands run from the repository root.

```
# unit tests (offline)
python -m pytest -q tests/test_factcheck_level_a.py tests/test_factcheck_level_b.py

# scores from the final manual labels
python -m experiments.factcheck_exp1 --score results/output_factcheck/level_a/annotation.xlsx
python -m experiments.factcheck_levelb --score results/output_factcheck/level_b/annotation_v2.xlsx

# regenerate the automatic results (WARNING: this also rewrites the annotation sheets and keys;
# use a different --out to keep the labelled files)
python -m experiments.factcheck_exp1 --out <new_dir>/level_a
python -m experiments.factcheck_levelb --offline --data <data> --v1 <new_dir>/level_a/verdicts.jsonl --out <new_dir>/level_b
```
