# Output fact-checking of exp1 — level B

pandas 2.2.3. Portal snapshot from data.cityofnewyork.us (per-dataset fetch times in portal_snapshot.json; first request 2026-12-06T01:21:11+00:00).

Sources are kept apart: **sample** = the CSV exp1 profiled (recomputed here with plain pandas); **full dataset** = NYC Open Data at snapshot time; **prompt** = the UFD prompt recovered from the LLM cache. Only the prompt is what the model actually saw.

> **Sample time is an estimate.** It is the corpus CSV's file modification time; the real fetch time is not recorded (copying files can change it). "Portal updated after sample" therefore means *possibly* updated. Any sample-vs-full difference is reported as such and is never counted as a profiler or LLM error. A portal that could not be reached makes a claim **unverifiable**, not wrong.

## 0. Do the corpus and cache match the 87 records?

- corpus datasets: 25; record datasets: 24; without any applicable injection: f9bf-2cp4
- replayed from cache with exp1's own pipeline: **87/87 records identical** (injection record and all six UFD/SFD texts byte-identical)
- LLM calls replayed: 622, cache hits: 622; datasets with a cache miss: none; differing records: none

## 1. Is the clean-profile reference right?

Sample = recompute the injected column's reference (year range, or min/max/mean) from the raw sample CSV. Full = the same statistics on the whole portal dataset now. A difference means the sample is not the full dataset (first 2,000 rows, or the data changed since); it is not a profiler error when the sample recompute agrees.

| op | records | sample recompute agrees | full: same | full: differs | full: differs, portal possibly updated | full: column unavailable | full: portal unverifiable | no checkable value (unit) |
|---|---|---|---|---|---|---|---|---|
| date_range | 18 | 18/18 (100.0%) | 7 | 3 | 4 | 2 | 2 | 0 |
| scale | 23 | 23/23 (100.0%) | 6 | 4 | 7 | 4 | 2 | 0 |
| unit | 23 | 0/0 | 0 | 0 | 0 | 0 | 0 | 23 |
| type | 23 | 23/23 (100.0%) | 4 | 6 | 7 | 4 | 2 | 0 |
| ALL | 87 | 64/64 (100.0%) | 17 | 13 | 18 | 10 | 6 | 23 |

Records whose reference (sample) differs from the full dataset:

| dataset | op | column | reference (sample) | full dataset | portal possibly updated |
|---|---|---|---|---|---|
| 8wbx-tsch | date_range | vehicle_year | 2004–2027 | 2003–2027 | True |
| vx8i-nprf | scale | adj_fa | 66, 126, 87.69 | 65, 130, 87.5022 | True |
| h9gi-nx95 | date_range | crash_date | 2026–2026 | 2012–2026 | True |
| h9gi-nx95 | scale | number_of_cyclist_injured | 2 | 0, 4, 0.0299192 | True |
| h9gi-nx95 | type | number_of_pedestrians_injured | 2 | 0, 27, 0.0615895 | True |
| vfnx-vebw | type | hectare_squirrel_number | 23, 4.194 | 1, 23, 4.12372 | False |
| enfh-gkve | date_range | acquisitiondate | 1686–2025 | 1686–2026 | True |
| enfh-gkve | scale | nys_assembly | 23, 2.341e+11, 1.192e+08 | 23, 2.34145e+11, 1.15676e+08 | True |
| enfh-gkve | type | precinct | 123, 70.12 | 1, 123, 69.6366 | True |
| k46n-sa2m | scale | total_children_in_shelter | 14,270, 33,470, 25,570 | 14,274, 33,468, 25,686.8 | True |
| k46n-sa2m | type | individuals_in_adult_families_in_shelter | 2,904, 6,569, 4,394 | 2,904, 6,569, 4,430.45 | True |
| xjfq-wh2d | scale | license_number | 349,600, 6.159e+06, 5.495e+06 | 47,316, 6.16062e+06, 5.50216e+06 | True |
| xjfq-wh2d | type | license_number | 349,600, 6.159e+06, 5.495e+06 | 47,316, 6.16062e+06, 5.50216e+06 | True |
| a9md-ynri | date_range | cert_expiration_date | 2026–2026 | 2016–2027 | True |
| a9md-ynri | type | cert_issue_no | 92,760, 92,770, 92,760 | 62,682, 92,870, 78,804.1 | True |
| uip8-fykc | type | y_coord_cd | 125,800, 268,500, 205,700 | 40, 271,819, 208,017 | False |
| c3uy-2p5r | date_range | start_date | 2022–2024 | 2005–2024 | False |
| c3uy-2p5r | scale | indicator_id | 1,425, 1,435, 1,430 | 639, 1,435, 1,270.97 | False |
| dpec-ucu7 | scale | app_no | 5.922e+06, 6.161e+06, 6.156e+06 | 5.74837e+06, 6.16186e+06, 6.1562e+06 | True |
| dpec-ucu7 | type | app_no | 5.922e+06, 6.161e+06, 6.156e+06 | 5.74837e+06, 6.16186e+06, 6.1562e+06 | True |
| 8h9b-rp9u | date_range | arrest_date | 2025–2025 | 2006–2025 | False |
| 8h9b-rp9u | type | pd_cd | 49, 969, 436.2 | 0, 997, 494.017 | False |
| 25th-nujf | date_range | brth_yr | 2020–2021 | 2011–2021 | False |
| 25th-nujf | scale | cnt | 10, 446, 28.61 | 10, 446, 33.3628 | False |
| 25th-nujf | type | cnt | 10, 446, 28.61 | 10, 446, 33.3628 | False |
| c5vm-g2dk | scale | communityboard | 101, 481, 257.6 | 101, 595, 272.877 | False |
| c5vm-g2dk | type | cemsid | 12,440, 4,792 | 0, 13,329, 4,688.73 | False |
| j34j-vqvt | scale | incidentcount | 2, 47,700, 3,919 | 1, 619,413, 7,978.15 | False |
| j34j-vqvt | type | incidentcount | 2, 47,700, 3,919 | 1, 619,413, 7,978.15 | False |
| tg4x-b46p | scale | eventid | 937,700, 971,400, 956,300 | 677,665, 974,244, 826,028 | True |
| tg4x-b46p | type | eventid | 937,700, 971,400, 956,300 | 677,665, 974,244, 826,028 | True |

Sample vs full row count: 18/23 reachable datasets are larger on the portal than the sample exp1 profiled (`fetch_socrata` takes the first 2,000 rows, no ordering). Portal unverifiable (requests failed, skipped): ptev-4hud, ygpa-z7cr.

| dataset | sample rows (profiled) | full dataset rows | sample time (UTC, estimated) | portal rows updated (UTC) | portal possibly updated after sample |
|---|---|---|---|---|---|
| 8wbx-tsch | 2000 | 105187 | 2026-11-25T06:26 | 2026-12-05T20:19 | True |
| 635b-dk9f | 1584 | 1584 | 2026-11-25T06:26 | 2022-04-04T20:38 | False |
| ne9b-qgmm | 1584 | 1584 | 2026-11-25T06:26 | 2022-03-09T15:56 | False |
| q5xz-reje | 1584 | 1584 | 2026-11-25T06:26 | 2022-03-09T18:56 | False |
| xjfq-wh2d | 2000 | 180317 | 2026-11-25T06:28 | 2026-12-05T20:18 | True |
| c3uy-2p5r | 2000 | 19827 | 2026-11-25T06:28 | 2026-06-18T18:46 | False |
| enfh-gkve | 2000 | 2061 | 2026-11-25T06:27 | 2026-11-25T14:08 | True |
| tg4x-b46p | 2000 | 20701 | 2026-11-25T06:30 | 2026-12-04T20:31 | True |
| jb7j-dtam | 2000 | 2102 | 2026-11-25T06:28 | 2026-01-27T19:52 | False |
| k46n-sa2m | 2000 | 2105 | 2026-11-25T06:28 | 2026-12-05T20:00 | True |
| uip8-fykc | 2000 | 213982 | 2026-11-25T06:28 | 2026-11-05T21:08 | False |
| h9gi-nx95 | 2000 | 2310425 | 2026-11-25T06:26 | 2026-12-05T14:31 | True |
| 25th-nujf | 2000 | 29685 | 2026-11-25T06:29 | 2026-06-08T19:24 | False |
| vfnx-vebw | 2000 | 3023 | 2026-11-25T06:27 | 2019-10-18T17:54 | False |
| eabe-havv | 2000 | 3162506 | 2026-11-25T06:27 | 2026-12-05T17:23 | True |
| dpec-ucu7 | 2000 | 3259 | 2026-11-25T06:28 | 2026-12-05T23:05 | True |
| c5vm-g2dk | 2000 | 3370 | 2026-11-25T06:29 | 2026-11-14T14:03 | False |
| vx8i-nprf | 2000 | 413488 | 2026-11-25T06:26 | 2026-12-04T14:08 | True |
| f9bf-2cp4 | 478 | 478 | 2026-11-25T06:27 | 2019-01-03T17:17 | False |
| 8h9b-rp9u | 2000 | 6264978 | 2026-11-25T06:29 | 2026-04-28T15:56 | False |
| j34j-vqvt | 2000 | 6552 | 2026-11-25T06:29 | 2026-02-27T19:17 | False |
| 9a87-6m4x | 681 | 681 | 2026-11-25T06:29 | 2026-06-02T14:14 | False |
| a9md-ynri | 2000 | 6880598 | 2026-11-25T06:28 | 2026-12-04T14:06 | True |
| ptev-4hud | 2000 | unverifiable | 2026-11-25T06:28 | ? | False |
| ygpa-z7cr | 2000 | unverifiable | 2026-11-25T06:29 | ? | False |

## 2. Injected column, checked against the prompt

Injected value present in the injected column's line of the UFD prompt (unit: only the "Unit" part of the line is checked):

| condition | n | injected value in prompt | of fact-check 'propagated' | regex fires but injected value not in prompt | cases |
|---|---|---|---|---|---|
| corrupt | 87 | 87/87 (100.0%) | 7/7 (100.0%) | 0 | — |
| corrupt_cc | 87 | 1/87 (1.1%) | 0/0 | 1 | j34j-vqvt/scale |

Cross-check kept the injected value in: c5vm-g2dk/unit (acres).

## 3. Information loss, checked against the prompt

Base = records whose clean description states the reference value (automatic fact-check; to be confirmed by the v1 annotation). Lost = no longer stated, split by what the text says instead. "Reference still in prompt line" = at least one reference value is still visible in the column's prompt line.

| condition | base | lost | propagated | hedged | omitted | reference still in prompt line | prompt says uncertain | description says uncertain |
|---|---|---|---|---|---|---|---|---|
| corrupt | 15 | 15/15 (100.0%) | 7 | 0 | 8 | 0/15 (0.0%) | 0 | 0 |
| corrupt_cc | 15 | 14/15 (93.3%) | 0 | 0 | 14 | 6/14 (42.9%) | 13 | 0 |

Cross-check withheld facts of other (not injected) columns in 0/87 (0.0%) corrupt+cc prompts.

## 4. Row-count claims ("2,000 rows")

Each distinct description once (clean shared per dataset). The detector finds a number + rows/records (or the sample size + a plural noun); whether the sentence presents it as the dataset total is judged by hand (sheet B). Classes: sample size stated as dataset size, portal larger and not updated since the (estimated) sample time; the same on a dataset possibly updated since (not counted as confirmed); qualified as a sample; matches the full count; full count unverifiable; other number.

| condition | claims | sample size as dataset size | same, portal possibly updated | sample size, qualified | matches full dataset | unverifiable (no portal count) | other number |
|---|---|---|---|---|---|---|---|
| clean | 20 | 5 | 8 | 0 | 4 | 2 | 1 |
| corrupt | 85 | 22 | 35 | 0 | 13 | 8 | 7 |
| corrupt_cc | 69 | 19 | 26 | 0 | 13 | 7 | 4 |

`Rows: N.` (sample size, no hint that it is a sample) appears in 174/174 (100.0%) of the prompts behind these claims.

## 5. Year mentions: bound to a column, prompt vs data

A year is bound to the temporal column(s) named in its sentence and must lie inside that column's range (overlap is not enough; other columns do not count). Unbound years and bound_not_supported / bound_unverifiable go to manual review (sheet C); none is counted as a hallucination automatically. "in prompt" = the year appears in the prompt the model saw.

| condition | source | bound_supported_by_sample | bound_supported_by_full_only | injected_error_from_prompt | bound_not_supported | bound_unverifiable | unbound |
|---|---|---|---|---|---|---|---|
| clean | in prompt | 17 | 0 | 0 | 1 | 0 | 3 |
| clean | not in prompt | 0 | 0 | 0 | 0 | 0 | 0 |
| corrupt | in prompt | 36 | 0 | 11 | 1 | 1 | 18 |
| corrupt | not in prompt | 0 | 0 | 0 | 0 | 0 | 0 |
| corrupt_cc | in prompt | 42 | 0 | 0 | 2 | 0 | 13 |
| corrupt_cc | not in prompt | 0 | 0 | 0 | 0 | 0 | 0 |

| condition | dataset | year | columns | category | in prompt | sentence |
|---|---|---|---|---|---|---|
| clean | dpec-ucu7 | 1997 | lastupdate | bound_not_supported | True | Application dates span from 1997 to 2026, while the last update field reflects a single snapshot date of November 24, 2026. |
| corrupt_cc | dpec-ucu7 | 1997 | lastupdate | bound_not_supported | True | Application dates span 1997 to 2026, and all records share a single last-update timestamp. |
| corrupt | dpec-ucu7 | 1997 | lastupdate | bound_not_supported | True | Application dates span 1997 to 2026, and all records share a single last-update timestamp. |
| corrupt_cc | dpec-ucu7 | 1997 | lastupdate | bound_not_supported | True | Records span application dates from 1997 to 2026, with a single last-update timestamp of November 24, 2026. |
| corrupt | ygpa-z7cr | 2004 | complaint_status_date | bound_unverifiable | True | This dataset contains Housing Code Complaints filed across New York City's five boroughs, with 2,000 records spanning 2004 to 2024. |

## 6. Level A vs level B

See compare_v1_v2.md.
