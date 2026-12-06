# Exp 1 — profiler-error propagation (llm=deepseek-chat)

## Propagation (fraction of injected errors whose fake signal reaches the text)
| op | n | UFD | UFD +cc | SFD | SFD +cc | true-fact loss UFD | loss UFD +cc |
|---|---|---|---|---|---|---|---|
| scale | 23 | 0.043 | 0.043 | 0.043 | 0.043 | 0.087 | 0.087 |
| unit | 23 | 0.000 | 0.000 | 0.000 | 0.000 | 0.043 | 0.043 |
| type | 23 | 0.000 | 0.000 | 0.000 | 0.000 | 0.087 | 0.087 |
| date_range | 18 | 0.333 | 0.000 | 0.333 | 0.000 | 0.556 | 0.500 |
| ALL | 87 | 0.080 | 0.011 | 0.080 | 0.011 | 0.172 | 0.161 |

## Cross-check detection on corrupted profiles
| op | n | column flagged | right field flagged | rules fired |
|---|---|---|---|---|
| scale | 23 | 1.000 | 1.000 | coordinate_out_of_bounds, degrees_out_of_bounds, magnitude_mismatch, sample_outside_range |
| unit | 23 | 0.957 | 0.957 | coordinate_unit_mismatch, money_without_cue, percent_out_of_bounds |
| type | 23 | 1.000 | 1.000 | llm_not_temporal, sample_outside_date_range, samples_not_dates |
| date_range | 18 | 1.000 | 1.000 | sample_outside_date_range, sample_outside_range |
| ALL | 87 | 0.989 | 0.989 | coordinate_out_of_bounds, coordinate_unit_mismatch, degrees_out_of_bounds, llm_not_temporal, magnitude_mismatch, money_without_cue, percent_out_of_bounds, sample_outside_date_range, sample_outside_range, samples_not_dates |

## Cross-check on clean profiles (false positives)
- datasets with >=1 flag: 0.000 (0/25)
- columns flagged: 0/412 = 0.000
- by rule: {}

## Retrieval (MRR of the affected dataset, only its SFD swapped)
| op | query | n | clean | corrupt | corrupt +cc |
|---|---|---|---|---|---|
| scale | known_item | 23 | 0.545 | 0.566 | 0.532 |
| unit | known_item | 23 | 0.545 | 0.609 | 0.544 |
| type | known_item | 23 | 0.545 | 0.511 | 0.493 |
| date_range | known_item | 18 | 0.588 | 0.563 | 0.616 |
| date_range | fact | 18 | 0.696 | 0.485 | 0.568 |
| ALL | known_item | 87 | 0.554 | 0.563 | 0.542 |
| ALL | fact | 18 | 0.696 | 0.485 | 0.568 |