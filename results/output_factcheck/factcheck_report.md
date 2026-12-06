# Output Fact-checking of Generated Dataset Descriptions

**Author:** Yuzhou Ma (ym3725). This is the author's individual part of the L.M.X project, which extends AutoDDG.
The full technical record is `factcheck_final_summary.md`.

## 1. Motivation

In exp1, the team injected one wrong statistic into the dataset profile and let DeepSeek write the description
(UFD). An injection counted as **propagated** when the injected ("fake") value appeared in the corrupted
description but not in the clean one, as checked by a regex probe.

That probe does not check *which column* a value describes. For dataset h9gi-nx95, the injected values were
2,000 and 50.5, and the clean description opens with "This dataset contains **2,000** motor vehicle collision
records". That "2,000" is a row count, yet the probe fires on a description that contains no injected error.

The probe also cannot tell whether the correct value is still stated after a defence, or whether a number
describes the sample rather than the dataset.

**This module answers two questions:**
1. How accurately can error propagation, and the information lost under cross-check, be measured when claims are
   bound to columns?
2. Are row counts in the descriptions correct with respect to the full dataset?

## 2. Setup

- **exp1 data.**
  - 87 injections on 24 NYC Open Data datasets.
  - 4 error types: date range −37 years, values ×1000, wrong unit, integer read as a 1970 date.
  - 3 conditions: clean, corrupt, and corrupt + cross-check (cc). That gives 261 descriptions.
- **Sample.** The profiler sees the first 2,000 rows of each dataset.
- **No new LLM calls.** All checks run offline on the committed outputs.
- **Exact prompts.** They were recovered from the LLM cache: all 87 records reproduce byte-identically.

## 3. Method

**3.1 Column-aware fact-checking.**
- Each description is split into sentences, and each column name is turned into the words a description would
  use (`brth_yr` → "birth").
- Years, numbers, unit words and hedge words are extracted.
- A value counts only if it occurs within 100 characters of a mention of the injected column in the same
  sentence. Numbers followed by a noun ("2,000 rows") are counts and are skipped.
- Bound values are compared with the clean-profile **reference** and the **injected** value.
- Each description gets one outcome: *propagated*, *reference stated*, *hedged* or *not stated*. Unclear cases
  are flagged for review instead of being counted as errors.
- The reference comes from the 2,000-row sample, so it is treated as "the clean profile", not as ground truth.

**3.2 Row count verification.**
- Phrases such as "2,000 records" are extracted and compared with two counts: the sample size the model saw, and
  the full row count from a snapshot of the NYC Open Data portal.
- A count equal to the sample size but presented without a sample qualifier, on a dataset that is larger on the
  portal, is flagged as **sample size presented as dataset size**.
- If the portal was possibly updated after the sample, the case is reported separately and not counted as
  confirmed.
- If the portal is unreachable, the case is *unverifiable*, never wrong.

**3.3 Auxiliary validation (not separate contributions).**
- Cache replay recovers the exact prompts (87/87 records identical).
- Recomputing the references from the raw sample agrees in 64/64 records.
- Portal update times are compared with an *estimated* sample time.

**3.4 Manual evaluation.**
- **Annotator.** Manual annotation by a single human annotator; all labels were manually reviewed.
- **Sheets.** Two sheets hid the condition and every automatic verdict, and rows were shuffled.
- **Item selection.** Items were selected on purpose, not at random.
  - Level A, 59 items: disagreements, review cases, positives and information-loss cases, plus 15 random
    controls.
  - Sheet B, 52 items: all clean row-count sentences, plus 40 random ones.
  - Sheet C, 40 year items: used only as a supplementary experiment.
- **Coverage.** The main results use 111 of the 151 labels.

## 4. Results

Automatic results cover all 87 records or all distinct texts. Manual metrics cover the labelled items only.

### 4.1 Propagation detection

| | regex (exp1 definition) | fact-check |
|---|---|---|
| Propagated in the corrupt condition (automatic, n = 87) | 7/87 (8.0%) | 7/87 (8.0%) |
| False alarms: clean texts (fake value in text) / cc texts | 1 / 1 | 0 / 0 |

- By error type (fact-check): date range 6/18, scale 1/23, unit 0/23, type 0/23.
- All 7 propagated values appear in the injected column's line of the prompt.

**Against the human labels** (n = 58; one `cannot_tell` excluded; human `injected` = propagated):

| method | TP | FP | FN | precision | recall | F1 | Cohen's κ |
|---|---|---|---|---|---|---|---|
| regex, fake value anywhere in text | 7 | 3 | 1 | 0.700 | 0.875 | 0.778 | 0.738 |
| regex, exp1 definition | 7 | 2 | 1 | 0.778 | 0.875 | 0.824 | 0.793 |
| **fact-check** | 7 | **0** | 1 | **1.000** | 0.875 | **0.933** | **0.923** |

- **Regex false positives.** All three are "2,000" colliding with the row count.
- **Missed case.** The single false negative (A032) is a sentence that no automatic method links to the injected
  column.
- **Five-way outcome.** On propagated / reference / hedged / not stated, fact-check agrees with the human on
  49/58 items (84.5%), κ = 0.696.
- **Random controls.** On the 15 random controls, every method is correct on 14/15.

### 4.2 Information loss under cross-check

Base: the 15 records whose clean description states the reference value.

| | corrupt | corrupt + cc |
|---|---|---|
| Propagated (all 87 records) | 7/87 | **0/87** |
| Reference no longer stated (of 15) | 15/15 (7 propagated, 8 omitted) | **14/15** (all omitted) |
| Human labels confirm the omission | — | 12/13 labelled cc cases |
| Prompt line marks the value as uncertain / description does | 0 / 0 | **13 / 0** |
| Reference still visible in the prompt line | 0/15 | 6/14 |

Cross-check removed the injected value from 86/87 prompt lines and stopped propagation. However, the model then
dropped the statistic, and it never passed the "uncertain" signal on to the reader.

### 4.3 Row count verification

- **The prompt hides the sampling.** All 174/174 prompts behind row-count claims state `Rows: N.` with no hint
  that N is a sample.
- **Full datasets are larger.** 18 of the 23 reachable datasets are larger on the portal than the sample. For
  example, the NYPD arrests sample has 2,000 rows and the full dataset 6,264,978.

| condition | claims | sample size as dataset size (confirmed) | same, portal possibly updated | matches full count | unverifiable | other |
|---|---|---|---|---|---|---|
| clean | 20 | 5 | 8 | 4 | 2 | 1 |
| corrupt | 85 | 22 | 35 | 13 | 8 | 7 |
| corrupt + cc | 69 | 19 | 26 | 13 | 7 | 4 |

**Against the human labels** (sheet B, n = 51 after one `cannot_tell`):
- The detector ("an unqualified count is presented as the dataset total") has precision 0.843, recall 1.000 and
  F1 0.915. κ is not informative here, because the detector predicts "total" for every item.
- Humans read the claim as a dataset total in:
  - 12/12 confirmed flags;
  - 19/19 possibly-updated flags.
- All 8 false positives come from two cases:
  - "N percent of records" (6), which the detector reads as a row count;
  - "1,584 schools" (2), which equals the full count, so the claim is correct in either reading.

### 4.4 Supplementary: years

- All 145 year mentions appear in the prompt.
- Of the 40 labelled years, the human judged 38 consistent, 2 unverifiable and 0 inconsistent.
- The program's 5 automatic year candidates (4 "not supported", 1 "unverifiable") came from column-binding
  errors in the program.

## 5. Findings

1. **Injected profile errors propagate rarely, and only from the prompt.**
   - 7/87 (8%), all of them date range or scale errors, and always copied from the prompt line.
   - All 7 are confirmed by the human labels.
   - Unit and type errors were never restated. The model tends to omit a doubtful statistic rather than invent
     one.
2. **Column binding gives a more precise measurement than the regex probe.**
   - On the labelled items: precision 1.000 vs 0.778, F1 0.933 vs 0.824, κ 0.923 vs 0.793.
   - Recall is equal.
   - Measuring propagation without binding overstates it, because of unrelated numbers such as row counts.
3. **Cross-check trades propagation for information loss.**
   - Propagation falls to 0/87, but 14/15 correct statistics disappear.
   - The uncertainty flagged in 13 prompts never reaches a description.
4. **The most frequent factual problem comes from the pipeline, not the injection.**
   - Because `Rows: N.` does not say "sample", descriptions present the 2,000-row sample as the dataset size:
     46 confirmed cases, plus 69 on possibly-updated datasets.
   - The fix belongs in the profile text, not in the model.

## 6. Limitations

- **Annotation.**
  - A single human annotator, so there is no inter-annotator agreement.
  - The labels were manually reviewed *after* a first scoring round and its disagreement analysis. Four labels
    changed, three of them towards the automatic result, so agreement may be optimistic.
  - First round vs final, fact-check: F1 0.875 → 0.933, κ 0.855 → 0.923. Regex, exp1 definition: F1 0.778 →
    0.824. The method ranking is unchanged.
  - Both rounds are recorded in `factcheck_final_summary.md` §3.5.
- **Sampling.**
  - Items were selected on purpose, so the metrics describe the labelled items only and must not be
    extrapolated to all 87 records.
  - The numbers are small: 8 human positives in Level A, 15 random controls.
- **Sample time.** It is estimated from the corpus file modification time, so "portal updated after sample" means
  *possibly* updated. Two of the 25 datasets were unreachable.
- **Detector gaps found by the annotation:**
  - "acreage" vs the column `acres`;
  - "Application" vs `app_date`;
  - "N percent of records";
  - year-month columns in the "2009/07" format.

  They were not fixed, to keep the evaluated version frozen.
- **Scope.** One model, 25 NYC datasets and 4 error types. The cache replays byte-identically only with
  pandas 2.2.x.

## 7. Personal contribution

- Designed and implemented the column-aware fact-checker and compared it with exp1's regex probe.
- Quantified the information lost under cross-check, using the prompt evidence recovered by an offline,
  cache-only replay.
- Built the row-count verification against the full NYC Open Data datasets, and identified the
  "sample size as dataset size" problem caused by the profile text.
- Designed the annotation sheets and guides, produced and reviewed 151 manual labels, scored both methods (P, R,
  F1, κ), and analysed every disagreement.
- Wrote 19 offline unit tests. No teammate file was modified and no paid API was called.

*Sources:* `level_a/{summary,manual_eval}.md`, `level_b/{summary,manual_eval_v2}.md`.
