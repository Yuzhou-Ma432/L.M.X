# Annotation guide v2 (level B: row counts and years)

This sheet complements the level-A sheet (annotation.xlsx). Values of the injected column are judged there
and are not repeated here; descriptions already shown in the level-A sheet are left out of sheet B. Both
sheets are blind: no experiment condition, no automatic verdict, random order. Do not open
annotation_v2_key.csv until you have finished. Judge every row on its own; do not use other rows.

## Background
- The experiment fetched only the first 2,000 rows of each dataset (all rows if fewer). The profile the
  model saw says "Rows: 2000." and does not say that this is a sample.
- Full datasets are usually much larger than 2,000 rows. "2,000 rows" is right for the sample and often
  wrong for the full dataset.
- The portal data was fetched afterwards; some datasets were updated after the experiment, and the sample
  time can only be estimated. The "full dataset" ranges may therefore be wider than at experiment time; that
  alone does not show a model or profiler error.
- Judge only **what the sentence says** and whether it matches the facts given; the final correctness is
  computed by the program.

## Sheet B_row_counts
Each row is one sentence of a description and one "number + noun" snippet from it (e.g. "2,000 rows",
"2,000 candidates"). Judge only what the number refers to in the sentence, not whether it is right.

| label | choose when |
|---|---|
| `as_dataset_total` | the sentence presents the number as the size of the **whole dataset** (rows / records / items), e.g. "This dataset contains 2,000 records" |
| `as_sample` | the sentence says explicitly that it is a sample, subset, first N rows, "at least", etc. |
| `unclear_scope` | it is a row count, but it is unclear whether it refers to the whole dataset or to a sample |
| `not_row_count` | the number is not a row count (e.g. "2,000 distinct dates" counts distinct dates, or another count) |
| `cannot_tell` | cannot decide |

## Sheet C_years
Each row is one sentence of a description and one year in it. Two sets of facts are given per column:
- **year range per temporal column (sample)**: minimum and maximum year of every date / year column in the
  experiment's sample;
- **year range per temporal column (full dataset)**: the same column on the full portal data;
  "not available" or "portal unreachable" means this evidence is missing.

| label | choose when |
|---|---|
| `consistent` | the year describes the data, and lies inside the range of **the field the sentence talks about** (sample or full dataset) |
| `inconsistent` | the year describes the data, the field is identifiable, both sets of facts exist, and the year lies outside that field's range |
| `not_about_data` | the year does not describe the time of the data (e.g. a year in the title, a survey name such as "2019 School Survey", an outside event, a law) |
| `unverifiable` | the year describes the data, but the relevant field's range is missing ("not available" / "portal unreachable") and the sample does not support it |
| `cannot_tell` | the field the sentence talks about cannot be identified, or you cannot decide |

Rules:
1. **Judge against the field**: compare only with the field the sentence talks about. A year that happens to
   fall in the range of another, unrelated temporal column is not `consistent`.
2. **The year must lie inside the range**: "the 2020s" only overlaps a 2025–2025 range and does not lie
   inside it; if unsure, choose `cannot_tell` and explain in the notes.
3. If the sentence does not name a field and the data has several temporal columns, choose `cannot_tell`.
   If there is only one temporal column and the sentence clearly describes the period the data covers,
   compare with that column.
4. If the sample and full-dataset ranges differ, `consistent` with either is enough; say which one in the notes.
5. `inconsistent` is not a hallucination verdict. It can come from a wrong profile, an incomplete sample, a
   later data update, or the model itself; the source is traced by the program from the prompt. When
   evidence is missing, choose `unverifiable`, not `inconsistent`.

## When you are done
1. Save the file (do not change item_id, the header or the row order). The label is required; confidence
   (high / medium / low) and notes are optional.
2. Run: `python -m experiments.factcheck_levelb --score results/output_factcheck/level_b/annotation_v2.xlsx`
   (writes `results/output_factcheck/level_b/manual_eval_v2.md`).
3. With a second annotator, add `--score2 <other.xlsx>` to compute Cohen's kappa.
4. Items are not a random sample (sheet B = all clean sentences plus a random sample of corrupted ones;
   sheet C = every year the program cannot settle plus a small random control). Scores describe these items
   only and must not be extrapolated to all 87 records.
