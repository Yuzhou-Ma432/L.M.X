# Manual evaluation vs automatic methods

labelled: 59/59 items; cannot_tell: 1

Label counts: {"not_stated": 34, "injected": 8, "reference": 16, "cannot_tell": 1}

## Propagation detection vs human (injected/both = propagated)

> Items were **purposively selected** (disagreements, review cases, positives, information loss) plus a small random control. Precision / recall below describe these items only; they are not estimates for all 261 texts. Population rates stay the automatic ones over all 87 records; the annotation checks whether those automatic labels are right.

Labelled items by selection reason: {"information loss": 21, "random control": 15, "positive (both methods)": 7, "review": 12, "disagreement": 3}

| items | method | TP | FP | FN | TN | precision | recall | F1 | accuracy | kappa vs human |
|---|---|---|---|---|---|---|---|---|---|---|
| all labelled items | regex, fake in text | 7 | 3 | 1 | 47 | 0.700 | 0.875 | 0.778 | 0.931 | 0.738 |
| all labelled items | regex, exp1 definition | 7 | 2 | 1 | 48 | 0.778 | 0.875 | 0.824 | 0.948 | 0.793 |
| all labelled items | fact-check | 7 | 0 | 1 | 50 | 1.000 | 0.875 | 0.933 | 0.983 | 0.923 |
| random control only | regex, fake in text | 0 | 0 | 1 | 14 | n/a | 0.000 | 0.000 | 0.933 | 0.000 |
| random control only | regex, exp1 definition | 0 | 0 | 1 | 14 | n/a | 0.000 | 0.000 | 0.933 | 0.000 |
| random control only | fact-check | 0 | 0 | 1 | 14 | n/a | 0.000 | 0.000 | 0.933 | 0.000 |

Fact-check outcome agrees with human on 84.5% of 58 items (other_value counted as not_stated); Cohen's kappa 0.696.

## Items where fact-check and human differ

| item | condition | op | column | human | fact-check | regex fired |
|---|---|---|---|---|---|---|
| A006 | clean | date_range | start_date | reference | not_stated | False |
| A007 | corrupt | unit | acres | reference | not_stated | False |
| A010 | corrupt_cc | unit | acres | reference | not_stated | False |
| A018 | corrupt_cc | date_range | enteredon | reference | not_stated | False |
| A020 | corrupt | type | complaint_number | reference | not_stated | False |
| A028 | corrupt | type | cnt | reference | not_stated | False |
| A032 | corrupt | type | bin | injected | not_stated | False |
| A044 | corrupt | date_range | start_date | reference | not_stated | False |
| A045 | clean | date_range | enteredon | reference | not_stated | False |
