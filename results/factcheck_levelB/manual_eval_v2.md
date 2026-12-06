# Manual evaluation (level B)

labelled 92/92 items.

> Items are **not a random sample** of all claims: sheet B = every clean row-count sentence plus a random sample of corrupt / corrupt+cc ones (texts already in v1 excluded); sheet C = every year the program could not settle plus a small random control. Numbers below describe these items only and must not be extrapolated to all 87 records.

## Sheet B: row-count scope

Human label counts: {"as_dataset_total": 43, "not_row_count": 6, "unclear_scope": 2, "cannot_tell": 1}

Precision of the automatic "sample size stated as dataset size" flag (human = as_dataset_total): 12/12 (100.0%)

detector: unqualified row count = dataset total: TP 43, FP 8, FN 0, precision 0.843, recall 1.000, F1 0.915, Cohen's kappa vs human 0.000 (n=51, cannot_tell excluded)

| selection | n labelled | human as_dataset_total |
|---|---|---|
| all clean | 12 | 10 |
| random sample | 40 | 33 |

## Sheet C: years

| automatic | human | n |
|---|---|---|
| bound_not_supported | consistent | 3 |
| bound_supported_by_sample | consistent | 10 |
| bound_unverifiable | consistent | 1 |
| unbound | consistent | 24 |
| unbound | unverifiable | 2 |

Automatic category agrees with human on 10/14 (71.4%) items where the program makes a prediction (unbound and cannot_tell excluded).
Human `inconsistent` (candidate errors, source to be traced via the prompt): 0; `unverifiable`: 2.
