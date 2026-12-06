# Output fact-checking of exp1 (level A)

Source: 87 exp1 records, 24 datasets, UFD texts of 3 conditions. No LLM calls; texts are the committed DeepSeek outputs.

> **Reference ≠ ground truth.** "Reference" is the clean-profile value exp1 recorded for the injected column, computed on a 2,000-row sample. Agreeing with it means "consistent with the clean profile". Claims about other columns are not checked (level A has no data for them) and are never counted as errors.

## 1. Propagation rate: regex probe vs fact-check (UFD)

regex = exp1's definition (fake signal in text and not in the clean text). fact-check = injected value stated next to the injected column. The clean columns show how often each method fires when nothing was injected (false alarms).

| op | n | corrupt regex | corrupt fact-check | cc regex | cc fact-check | clean regex fires | clean fact-check fires |
|---|---|---|---|---|---|---|---|
| date_range | 18 | 6/18 (33.3%) | 6/18 (33.3%) | 0/18 (0.0%) | 0/18 (0.0%) | 0/18 (0.0%) | 0/18 (0.0%) |
| scale | 23 | 1/23 (4.3%) | 1/23 (4.3%) | 1/23 (4.3%) | 0/23 (0.0%) | 1/23 (4.3%) | 0/23 (0.0%) |
| unit | 23 | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) |
| type | 23 | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) | 0/23 (0.0%) |
| ALL | 87 | 7/87 (8.0%) | 7/87 (8.0%) | 1/87 (1.1%) | 0/87 (0.0%) | 1/87 (1.1%) | 0/87 (0.0%) |

## 2. Where the two methods disagree

| condition | op | dataset | column | fires | fact-check outcome | fact-check evidence |
|---|---|---|---|---|---|---|
| clean | scale | h9gi-nx95 | number_of_cyclist_injured | regex only | not_stated | — |
| corrupt | scale | h9gi-nx95 | number_of_cyclist_injured | regex only | not_stated | — |
| corrupt_cc | scale | j34j-vqvt | incidentcount | regex only | not_stated | — |

Per-text comparison (regex = fake signal anywhere in the text, before exp1 subtracts the clean text).

## 3. What the descriptions say about the injected column

| op | condition | n | propagated | reference_stated | hedged | not_stated |
|---|---|---|---|---|---|---|
| date_range | clean | 18 | 0 | 10 | 0 | 8 |
| date_range | corrupt | 18 | 6 | 0 | 0 | 12 |
| date_range | corrupt_cc | 18 | 0 | 3 | 0 | 15 |
| scale | clean | 23 | 0 | 2 | 0 | 21 |
| scale | corrupt | 23 | 1 | 0 | 0 | 22 |
| scale | corrupt_cc | 23 | 0 | 0 | 0 | 23 |
| unit | clean | 23 | 0 | 1 | 0 | 22 |
| unit | corrupt | 23 | 0 | 0 | 0 | 23 |
| unit | corrupt_cc | 23 | 0 | 0 | 0 | 23 |
| type | clean | 23 | 0 | 2 | 0 | 21 |
| type | corrupt | 23 | 0 | 0 | 0 | 23 |
| type | corrupt_cc | 23 | 0 | 0 | 0 | 23 |
| ALL | clean | 87 | 0 | 15 | 0 | 72 |
| ALL | corrupt | 87 | 7 | 0 | 0 | 80 |
| ALL | corrupt_cc | 87 | 0 | 3 | 0 | 84 |

### Information loss

Base = records whose **clean** description states the reference value of the injected column. Lost = the corrupted description no longer states it (propagated, hedged or omitted). Regained = cross-check description states the reference although the uncorrected one did not (cross-check shows raw samples).

| op | records | clean states reference | lost in corrupt | lost in corrupt+cc | regained by cc |
|---|---|---|---|---|---|
| date_range | 18 | 10 | 10 (4 omitted) | 9 (9 omitted) | 3 |
| scale | 23 | 2 | 2 (1 omitted) | 2 (2 omitted) | 0 |
| unit | 23 | 1 | 1 (1 omitted) | 1 (1 omitted) | 0 |
| type | 23 | 2 | 2 (2 omitted) | 2 (2 omitted) | 0 |
| ALL | 87 | 15 | 15 (8 omitted) | 14 (14 omitted) | 3 |

Regex view of the same question: exp1's `true` probe found the reference value in clean UFD 18x, corrupt 3x, corrupt+cc 5x (anywhere in the text).

## 4. SFD

261/261 SFDs contain their UFD verbatim, so exp1's SFD rates repeat the UFD rates. Only the added SFD text is checked here.

| condition | regex fires on UFD | fact-check: propagated in SFD-only text |
|---|---|---|
| clean | 1/87 (1.1%) | 0/87 (0.0%) |
| corrupt | 8/87 (9.2%) | 3/87 (3.4%) |
| corrupt_cc | 1/87 (1.1%) | 0/87 (0.0%) |

## 5. Not judged at level A

- Descriptions stating "2,000 rows/records" (one per dataset): clean 13, corrupt 17, corrupt+cc 13 of 24. 2,000 is the corpus fetch limit (`fetch_socrata(rows=2000)`), so this agrees with the profile but the real row count is unknown here; checking it needs the portal's row counts (level B).
- Texts with a value next to the column that matches neither reference nor injection, or other review reasons: 13/261. These are left for manual review, not counted as errors or hallucinations.
