# Output fact-checking of exp1 descriptions

**Author:** Yuzhou Ma (ym3725), part of L.M.X, an NYU Big Data project that extends AutoDDG.

**Research question.** Does detecting fewer propagated errors mean that LLM-generated dataset descriptions are
reliable?

The study checks the 261 descriptions that DeepSeek wrote in exp1 (Part 1).
- 87 injections of one wrong statistic, on 24 NYC Open Data datasets.
- 3 conditions per injection: clean, corrupt, and corrupt + cross-check ("cc").
- Each profile was computed on a 2,000-row sample.

No new LLM calls are made.

## Approach

- **Detection accuracy.** exp1's regex probe counts an injected value anywhere in the text as propagation. The
  column-aware check counts a value only when it is stated next to the injected column, and it skips counts
  such as "2,000 rows".
- **Evaluation coverage.** Checks what a propagation metric misses:
  - whether the reference value survives (information completeness);
  - whether row counts and years agree with the prompt, the sample and a portal snapshot (2026-12-06). The
    prompts are recovered by replaying exp1 from its LLM cache.

**Manual evaluation.** A single human annotator produced 151 manual labels, and all labels were manually
reviewed.
- Each sheet hides the condition and the automatic verdicts.
- Items were chosen on purpose, not sampled at random. The key files record why each item was chosen, and
  each workbook's `Guide` sheet holds the labelling rules.

| sheet | items | how items were chosen |
|---|---|---|
| propagation | 59 | disagreements, positives, review and information-loss cases, 15 random controls |
| row counts | 52 | all clean sentences, plus 40 random ones |
| years | 40 | all years the program could not settle, plus a random control |

## Findings

`detect`, `evidence` and `score` print these counts. The NYPD example comes from `level_b/row_claims.jsonl`
and `level_b/portal_snapshot.json`.

1. **Column binding removes false matches, and Part 1 holds.**
   - Both methods detect the same 7/87 propagations in the corrupt condition, all of them copied from the
     prompt.
   - Under cc, the regex reports 1/87 (a "2,000 rows" collision) and the fact-check 0/87.
   - Labelled corrupt and cc texts (n = 47), correct / false positive / missed: regex 7/1/1, fact-check 7/0/1.
     On all 58 labelled texts, P/R/F1: fact-check 1.000/0.875/0.933, regex 0.778/0.875/0.824.
2. **The cross-check removes the wrong value but does not restore the right one.** Of the 15 records whose
   clean text states the reference value (base chosen automatically), the reference is missing in 13/15
   corrupt and 13/15 cc texts by manual labels (automatic check: 15/15 and 14/15).

3. **The pipeline presents the sample as the dataset.**
   - The profile says `Rows: 2000.` without the word "sample".
   - None of the 174 row-count claims says the count is from a sample.
   - 46 claims, from 8 datasets, state the sample size as the dataset size, on datasets that are larger on the
     portal and not updated since. The annotator confirmed 12/12 of these flags.
   - Example: NYPD arrests are described as "2,000 records spanning December 28 to December 31, 2025"; the
     portal holds 6,264,978 rows covering 2006–2025.
   - All 145 year mentions appear in the prompt. Of 40 labelled years, 38 are consistent and 2 unverifiable.

## Limitations

- **Annotation.** One annotator, who also built the methods and selected the items. Four labels changed in a
  second review: A002, A008, A018 and B018.
- **Recall.** Recall beyond the labelled items is unknown.
  - The one missed case (A032) keeps its label, but the label is disputable.
  - An AI-assisted post-hoc check, used only as an internal quality check, found a paraphrased type error that
    both methods miss (xjfq-wh2d). It is not counted in any metric.
- **Overfitting.** The rules were written after seeing this corpus, and there is no held-out data.
- **Small numbers.** 7–8 positives, a 15-record base and 8 datasets.
- **Scope.** One model and 4 error types. Sample times are estimated, and 2 of the 25 datasets were
  unreachable on the portal.

## Files

```
robustddg/factcheck.py              column-aware check (check_text)
robustddg/factcheck_evidence.py     cache-only replay, sample facts, row-count and year claims
experiments/factcheck.py            detect | evidence | score
tests/test_factcheck.py             offline tests
results/output_factcheck/
  level_a/annotation.xlsx, annotation_key.csv        59 manual labels and item key
  level_b/annotation_v2.xlsx, annotation_v2_key.csv  92 manual labels and item key
  level_b/portal_snapshot.json        full-dataset snapshot (2026-12-06)
  level_b/row_claims.jsonl            174 row-count claims with evidence
  level_b/injected_with_prompts.jsonl injected column's prompt line, 261 texts
  level_b/prompts.jsonl               full prompts (local only, git-ignored)
```

The code that generated the annotation sheets and fetched the portal snapshot was removed. It is in commit
`5279791`, in `experiments/factcheck_exp1.py`, `experiments/factcheck_levelb.py` and
`robustddg/factcheck_level_b.py`. The commands quoted in the `Guide` sheets refer to those scripts.

## Reproduce

```
python -m pytest -q tests/test_factcheck.py
python -m experiments.factcheck detect      # propagation, disagreements, automatic information loss
python -m experiments.factcheck score       # all manual metrics
python -m experiments.factcheck evidence --data <dir with corpus/ and llm/>
```

- `detect` and `score` need only files in the repository.
- `evidence` needs the local exp1 corpus and LLM cache, which are not in the repository (default
  `D:/BigData/experiment_data`). It rewrites the three `level_b/*.jsonl` files.
- Identical replay needs pandas 2.2.x.
  - With pandas 2.2.3, numpy 2.0.2 and openpyxl 3.1.5, all 87/87 records replay identically and the files do
    not change.
  - With pandas 2.0.3, only 68/87 do.
- No command writes the annotation sheets or keys, and none calls an API.
