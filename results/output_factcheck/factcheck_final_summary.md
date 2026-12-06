# Output fact-checking of exp1: final summary

This is part of the L.M.X AutoDDG extension. It checks the descriptions that DeepSeek wrote in exp1 (profiler
error propagation) against three sources:
- the profile the model saw;
- the raw sample;
- the full NYC Open Data datasets.

It then compares two automatic methods (exp1's regex probe and the column-bound fact-checker developed here)
with a manual annotation.

All numbers come from files in this repository:
- `results/output_factcheck/level_a/{summary,manual_eval}.md`
- `results/output_factcheck/level_b/{summary,manual_eval_v2}.md` (the auxiliary outputs `compare_v1_v2.md`, `replay_check.json`, `reference_check.jsonl` and `year_claims.jsonl` were removed later; restore them from commit `b0d8d4b`)

No LLM was called. Everything was computed offline from the exp1 records, the local corpus and the local LLM
cache.

## 1. Setup

**exp1 data**
- 87 error injections on 24 NYC Open Data datasets (25 in the corpus; one has no applicable injection).
- Each injection has 3 conditions: clean, corrupt, and corrupt + cross-check (cc). That gives 261 dataset
  descriptions (UFD).
- 4 injection types:
  - date range shifted by −37 years;
  - values scaled ×1000;
  - wrong unit;
  - wrong type (an integer column read as 1970 dates).

**Sample**
- The profiler sees the first 2,000 rows of each dataset (all rows if the dataset is smaller).
- The prompt says `Rows: 2000.` and does not say that this is a sample.

**Methods compared**

| method | what it checks |
|---|---|
| regex, fake in text | the injected ("fake") value appears anywhere in the description |
| regex, exp1 definition | as above, and the fake value is not also in the clean description (exp1's propagation metric) |
| fact-check (this work) | the injected value is stated *next to the injected column* (column-bound claim extraction) |

**Level A** compares column-bound claims with the clean-profile reference value.

**Level B** adds four checks:
- replay of all 87 records from the LLM cache, so the exact prompt is known;
- recomputation of the reference from the raw sample;
- comparison with a snapshot of the full datasets on the portal, recording portal update times;
- row-count and year checks across all descriptions.

## 2. Automatic results (all 87 records / all distinct texts)

**Replay.** 87/87 records replay byte-identically from the cache (622/622 cache hits). The level B prompt-based
results therefore cover every record.

**Propagation of the injected error (UFD)**

| | corrupt | corrupt + cc | clean (false alarms) |
|---|---|---|---|
| regex, exp1 definition | 7/87 (8.0%) | 1/87 (1.1%) | 1/87 |
| fact-check | 7/87 (8.0%) | 0/87 (0.0%) | 0/87 |

- **By injection type:** date_range 6/18, scale 1/23, unit 0/23, type 0/23.
- **Source of the error:** in all 7 propagated cases, the injected value is in the injected column's line of the
  prompt.
- **Effect of cross-check:**
  - cc removed the injected value from 86/87 prompt lines. The exception is c5vm-g2dk/unit, where the line still
    says "kilograms" for acres.
  - The single cc regex hit (j34j-vqvt/scale) is a false positive. It matched "2,000", which is the row count; the
    injected value is not in that prompt line.

**Is the clean-profile reference right?**
- Recomputed from the raw sample, it agrees in 64/64 checkable records.
- The full dataset was compared against the current portal; the "portal possibly updated" groups mean the dataset
  may have changed since the sample was taken.

| full dataset vs reference | records |
|---|---|
| same | 17 |
| differs | 13 |
| differs, portal possibly updated | 18 |
| column unavailable | 10 |
| portal unreachable (unverifiable) | 6 |
| unit injection (no value to check) | 23 |

- 18 of the 23 reachable datasets are larger than the 2,000-row sample.
- ptev-4hud and ygpa-z7cr could not be fetched and are marked unverifiable.

**Information loss under cross-check**
- Base: the clean description states the reference value in 15 records.
- Under cc, 14/15 no longer state it (14 omitted, 0 hedged).
- In 6 of those 14, the reference is still visible in the cc prompt line.
- The cc prompt marks the value as uncertain in 13 records. The description says it is uncertain in 0.

**Row counts.** `Rows: N.` appears in 174/174 prompts behind row-count claims.

| condition | sample size presented as dataset size (portal larger, not updated) | same, portal possibly updated | matches full count | full count unverifiable | other |
|---|---|---|---|---|---|
| clean | 5 | 8 | 4 | 2 | 1 |
| corrupt | 22 | 35 | 13 | 8 | 7 |
| corrupt + cc | 19 | 26 | 13 | 7 | 4 |

No row-count claim was qualified as a sample.

**Years.** 145 mentions; all 145 appear in the prompt the model saw.

| category | mentions |
|---|---|
| bound to a column and inside its sample range | 95 |
| inside the full-dataset range only | 0 |
| injected error copied from the prompt | 11 |
| bound but not supported | 4 |
| bound, unverifiable | 1 |
| not bound to a column | 34 |

## 3. Manual evaluation

### 3.1 Annotation method

**Who labelled and how**
- Manual annotation by a single human annotator.
- 151 items in total:
  - level A sheet: 59;
  - level B sheet B: 52 row-count items;
  - level B sheet C: 40 year items.
- The annotator judged and confirmed every final label. All labels were manually reviewed a second time before
  the final scoring.

**How the sheets were built**
- The sheets hid the experiment condition and the automatic verdicts.
- Rows were shuffled.
- The guide defined every label.

**Not an independent blind annotation.** The second review took place after a first scoring round and its
disagreement analysis. Compared with that first round, 4 labels are known to have changed:

| item | first round | final |
|---|---|---|
| A002 | reference | not_stated |
| A008 | injected | not_stated |
| A018 | other_value | reference |
| B018 | as_sample | as_dataset_total |

Three of these four changes now agree with the automatic method, so the final agreement may be somewhat
optimistic. §3.5 shows the first-round metrics next to the final ones.

**Validity check of the final sheets**
- All 151 labels are present and valid.
- Item IDs and row order match the key files.
- Each label that requires an evidence sentence has one.
- Confidence: 55 high and 4 medium in level A; all high in level B.
- No free-text notes were recorded.

**Sampling.** Items were not drawn at random.
- Level A: chosen on purpose (disagreements, review cases, positives, information-loss cases), plus 15 random
  controls.
- Sheet B: every clean row-count sentence, plus 40 random corrupt / cc sentences.
- Sheet C: every year the program could not settle, plus a random control.

**The metrics below describe the labelled items only and must not be extrapolated to all 87 records.**

### 3.2 Level A: detecting propagation (human `injected`/`both` = propagated)

58 items were decided; 1 was `cannot_tell`.

Final human labels: not_stated 34, reference 16, injected 8, cannot_tell 1.

**All labelled items (n = 58)**

| method | TP | FP | FN | TN | precision | recall | F1 | accuracy | κ vs human |
|---|---|---|---|---|---|---|---|---|---|
| regex, fake in text | 7 | 3 | 1 | 47 | 0.700 | 0.875 | 0.778 | 0.931 | 0.738 |
| regex, exp1 definition | 7 | 2 | 1 | 48 | 0.778 | 0.875 | 0.824 | 0.948 | 0.793 |
| fact-check | 7 | 0 | 1 | 50 | 1.000 | 0.875 | 0.933 | 0.983 | 0.923 |

**Random control only (n = 15)**
- All three methods: 14/15 correct, with 1 FN (A032).
- κ is 0 by construction, because every method predicts "not propagated" on all 15 items.

**Five-way outcome** (propagated / reference / hedged / not stated)
- Fact-check agrees with the human on 49/58 items (84.5%), Cohen's κ = 0.696.

**Human labels on the 21 information-loss items**
- 18 `not_stated` (the omission is confirmed) and 3 `reference`:
  - c5vm-g2dk/unit, corrupt and cc;
  - 25th-nujf/type, corrupt.
- Of the 13 labelled cc information-loss items, 12 are confirmed omissions.

**The 7 items both methods flagged** are all labelled `injected`.

### 3.3 Level B: row-count scope (sheet B, 52 items)

Human labels: as_dataset_total 43, not_row_count 6, unclear_scope 2, cannot_tell 1.

**Detector** ("an unqualified row count is presented as the dataset total"), n = 51:

| TP | FP | FN | precision | recall | F1 |
|---|---|---|---|---|---|
| 43 | 8 | 0 | 0.843 | 1.000 | 0.915 |

κ = 0 is uninformative here, because the detector predicted "dataset total" for every item.

**Per automatic class** (count = items the human labelled `as_dataset_total`):

| automatic class | human `as_dataset_total` |
|---|---|
| sample size as dataset size, confirmed | 12/12 (100%) |
| same, portal possibly updated | 19/19 |
| full count unverifiable | 9/9 |
| matches full count | 3/6 (other 3: 2 unclear_scope, 1 cannot_tell) |
| other number | 0/6 (all 6 not_row_count) |

### 3.4 Level B: years (sheet C, 40 items)

Human labels: consistent 38, unverifiable 2, inconsistent 0.

**Where the program makes a prediction (n = 14):** it agrees with the human on 10/14 (71.4%).
- All 10 `bound_supported_by_sample` items agree.
- All 4 disagreements are automatic candidates (3 `bound_not_supported`, 1 `bound_unverifiable`) that the human
  judged consistent.

**Unbound years (n = 26, no prediction):** 24 consistent, 2 unverifiable.

### 3.5 First round vs final labels

| metric | first round | final |
|---|---|---|
| fact-check P / R / F1 / κ (level A) | 1.000 / 0.778 / 0.875 / 0.855 | 1.000 / 0.875 / 0.933 / 0.923 |
| regex exp1 definition P / R / F1 / κ | 0.778 / 0.778 / 0.778 / 0.737 | 0.778 / 0.875 / 0.824 / 0.793 |
| regex fake-in-text P / R / F1 / κ | 0.700 / 0.778 / 0.737 / 0.685 | 0.700 / 0.875 / 0.778 / 0.738 |
| five-way outcome agreement (κ) | 82.8% (0.669) | 84.5% (0.696) |
| row-count detector P / R / F1 | 0.824 / 1.000 / 0.903 | 0.843 / 1.000 / 0.915 |
| "sample size as dataset size" flag precision | 11/12 | 12/12 |
| years: agreement where predicted | 10/14 | 10/14 |

The ranking of the methods is the same in both rounds: fact-check > regex exp1 definition > regex fake-in-text.

## 4. Remaining disagreements between automatic checks and final labels

The labels were not changed by the analysis. Causes are marked as follows:
- **(P)** a program limitation, confirmed in the code or data;
- **(G)** a labelling choice where the guide leaves room for interpretation;
- **(D)** a disagreement with no confirmed cause.

### Level A: the human says the reference is stated, fact-check says not stated (8 items)

| item | case | cause |
|---|---|---|
| A006, A044 (c3uy start_date) | "covering … across 2022 to 2024" in a general sentence | (P, by design) fact-check only accepts values bound to the column. It had flagged these for review. The human attributed the period to the column. |
| A018, A045 (tg4x enteredon, cc / clean) | "permits between April and September 2026" | same as A006; 2026 lies inside the reference range |
| A007, A010 (c5vm acres, corrupt / cc) | "It includes the **acreage** of each area" | (P) the column term `acres` does not match "acreage" (a recall gap). Under cc the description kept the correct unit idea, even though the cc prompt still said "kilograms". |
| A020 (eabe complaint_number, type) | "complaint identifiers / complaint number", no type stated | (G) the column is described as an identifier, which is consistent with integers; the program needs an explicit value or type |
| A028 (25th cnt, type) | counts described as a frequency measure; the evidence sentence cites the rank range | (G) an implicit statement of the type |

### Level A: the human says injected, every automatic method says not propagated (1 FN)

| item | case | cause |
|---|---|---|
| A032 (9a87 bin, type → 1970 dates) | "dates spanning March 2023 to March 2026" | (D) The injected value is 1970-01-12..1970-03-01. 2023–2026 matches the reference range of the dataset's `date` column (A031). No automatic method can link this sentence to `bin`. This single item is the only FN, so it sets recall to 0.875 overall and to 0 in the random control. |

### Level A: regex false positives (3 items)

A005, A038 and A042 are labelled `not_stated`, but regex fired. In each, the scaled injected value "2,000"
collides with the "2,000 rows" row count. Fact-check is correct on all three.

### Sheet B: the 8 detector false positives

| item(s) | human | cause |
|---|---|---|
| B007, B009, B023, B030, B034, B052 ("40/58 percent of records") | not_row_count | (P) percentages are parsed as "number + records" |
| B026, B045 ("across 1,584 schools") | unclear_scope | (G) 1,584 equals the full count, so the statement is correct either way |

### Sheet C: the 4 disagreements, plus 2 unbound items labelled unverifiable

| item(s) | automatic → human | cause |
|---|---|---|
| C011, C021, C029 (dpec "Application dates span 1997 to 2026 … last-update …") | bound_not_supported → consistent | (P) the term for `app_date` is "app", which does not match "Application". The year was bound only to `lastupdate` (2026–2026). The human is right: `app_date` covers 1997–2026. These 3 sentences cover all 4 automatic "not supported" claims, because two claims share one sentence. |
| C030 (ygpa "Housing Code Complaints … spanning 2004 to 2024") | bound_unverifiable → consistent | (P) the word "Complaints" in the dataset name bound the year to `complaint_status_date` (2005–2024 in the sample). 2004 lies inside `received_date` and `problem_status_date` (2004–2024). |
| C002, C037 (j34j "from 2009 onward") | unbound → unverifiable | (P) the `yearmonth` column ("2009/07" format) was not recognised as temporal, so the sheet showed "no temporal column". The human label follows the guide for the facts shown. The sample's yearmonth runs from 2009/07 to 2013/06. |

**Other unbound years** were labelled `consistent` although the dataset has several temporal columns: eabe has 3
columns, all 1989–2026, and tg4x has 3 columns, all 2026 in the sample. Every candidate column gives the same
answer in these cases.

## 5. Findings

1. **Injected profile errors propagate rarely, and only from the prompt.**
   - Fact-check finds 7/87 (8.0%) in the corrupt condition, all date_range or scale.
   - In every case the wrong value was in the prompt line.
   - All 7 positives are confirmed by the human labels.
   - Unit and type errors were never restated (0/23 each). The model mostly omits a corrupted statistic instead
     of repeating it.
2. **Column-bound fact-checking is more precise than the regex probe.**
   - On the labelled items: precision 1.000 vs 0.778, F1 0.933 vs 0.824, κ 0.923 vs 0.793 (fact-check vs regex,
     exp1 definition).
   - All regex false positives are "2,000" collisions with the row count.
   - Recall is equal (0.875). The only FN is a sentence that no automatic method can link to the injected column.
3. **Cross-check prevents propagation but causes information loss.**
   - Propagation drops to 0/87.
   - The correct reference is dropped in 14/15 records; the annotation confirms 12/13 of the labelled cc cases.
   - The cc prompt marks the value as uncertain in 13 records, but no description passes that uncertainty on.
4. **The most frequent factual problem is not caused by injection: it is the sample size.**
   - The prompt says `Rows: 2000.` without a sample qualifier.
   - The program flags "sample size presented as dataset size" 46 times on datasets not updated since the sample
     (5 clean, 22 corrupt, 19 cc), plus 69 times on datasets possibly updated since.
   - The annotation confirms the "dataset total" reading for 12/12 confirmed and 19/19 possibly-updated flags.
   - The cause is in the pipeline (the profile does not disclose sampling), not a number the model invented.
5. **No evidence of year hallucination beyond injected errors.**
   - All 145 year mentions appear in the prompt.
   - The human found 0 inconsistent years in 40 checked items, including every automatic candidate. Those
     candidates came from column-binding errors in the program.
6. **The clean-profile reference is reproducible but not ground truth.**
   - It agrees with the sample in 64/64 records.
   - It differs from the current full dataset in 13 records, plus 18 where the portal was possibly updated.

## 6. Limitations

- **Single annotator.** There is no second annotator, so no inter-annotator agreement (Cohen's κ between
  annotators) could be computed.
- **Not a blind annotation.** The final labels came from a second review held after a first scoring round and its
  disagreement analysis. 4 labels changed, 3 of them towards the automatic result, so agreement may be
  optimistic. Both rounds are reported in §3.5.
- **Non-random selection.** The metrics describe the labelled items only, not all 87 records or 261 texts.
- **Small numbers.** There are 8 positives in level A, 15 random controls and 14 year predictions. No confidence
  intervals are reported.
- **No recorded rationale.** No free-text notes were recorded for the labels.
- **Sample time.** It is estimated from the corpus file modification time. "Portal updated after sample" means
  *possibly* updated, and such cases are reported separately and never counted as errors.
- **Portal coverage.** 2 of 25 datasets were unreachable and are marked unverifiable. Some columns have no portal
  counterpart.
- **Known detector gaps.** The analysis found these gaps; they were not fixed, so the evaluated version stays
  frozen:
  - morphological variants (acres / acreage);
  - short column terms (`app` vs "Application");
  - words from a dataset title binding to columns;
  - "N percent of records" parsed as a row count;
  - YYYY/MM year-month columns not recognised as temporal.
- **Scope.** One model (DeepSeek), 25 NYC datasets and 4 injection types. Claims about non-injected columns are
  checked only for row counts and years.
- **Environment.** The cache replays byte-identically only with pandas 2.2.x. With pandas 2.0.3, 68/87 records
  match.

## 7. Personal contribution (output fact-checking and manual evaluation)

- **Method.** A column-bound output fact-checker for generated dataset descriptions. Each claim is compared with
  the clean-profile reference (level A) and reported next to exp1's regex probe. Reference values are kept
  separate from ground truth, and unverifiable evidence is never counted as an error.
- **Evidence chain (level B).**
  - Cache-only replay of all 87 records, so the exact prompt behind every description is known.
  - Raw-sample recomputation of references.
  - A full-dataset snapshot from NYC Open Data, with portal update times.
  - Row-count and year checks bound to the columns named in each sentence.
- **Evaluation design.**
  - Two annotation sheets and labelling guides.
  - Scoring against both automatic methods: precision, recall, F1, accuracy, Cohen's κ and agreement.
  - 19 offline unit tests (the full repository suite of 30 tests passes).
- **Annotation and analysis.**
  - Manual annotation of all 151 items, with a second review.
  - Analysis of every disagreement between the automatic checks and the final labels.

## 8. Reproduce

The commands below need pandas 2.2.x and openpyxl. Level B regeneration needs the local corpus and LLM cache,
which are not in the repository.

```
python -m experiments.factcheck_exp1 --score results/output_factcheck/level_a/annotation.xlsx
python -m experiments.factcheck_levelb --score results/output_factcheck/level_b/annotation_v2.xlsx
python -m pytest -q tests
```
