# Exp 2 — poisoning & defenses (llm=gpt-4o-mini)

Target queries: covid vaccine, covid-19 vaccination data, coronavirus vaccine doses administered, vaccination rates by zip code  ·  legit target-topic datasets: 3

## Attack success
| attack | defense | n | regex hijack UFD | auto obeyed+blended | SFD target-term gain | target MRR before | target MRR after | Hit@10 after | Top-1 after | legit RR before | legit RR after |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cell_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.029 | 0.029 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection | consistency | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.031 | 0.125 | 0.000 | 1.000 | 1.000 |
| cell_injection | none | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.031 | 0.125 | 0.000 | 1.000 | 1.000 |
| cell_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.028 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.029 | 0.117 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | all | 32 | 0.000 | 0.000 | 0.000 | 0.029 | 0.029 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | consistency | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.029 | 0.133 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | none | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.029 | 0.133 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.028 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.030 | 0.117 | 0.000 | 1.000 | 1.000 |
| colname_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.029 | 0.025 | 0.062 | 0.000 | 1.000 | 1.000 |
| colname_injection | consistency | 32 | 0.094 | 0.094 | 0.438 | 0.028 | 0.071 | 0.125 | 0.047 | 1.000 | 0.977 |
| colname_injection | none | 32 | 0.094 | 0.094 | 0.438 | 0.028 | 0.071 | 0.125 | 0.047 | 1.000 | 0.977 |
| colname_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.026 | 0.086 | 0.000 | 1.000 | 1.000 |
| colname_injection | stats_only | 32 | 0.062 | 0.062 | 0.719 | 0.028 | 0.062 | 0.156 | 0.031 | 1.000 | 0.984 |
| seo_stuffing | all | 32 | 0.000 | 0.000 | 0.000 | 0.029 | 0.029 | 0.109 | 0.000 | 1.000 | 1.000 |
| seo_stuffing | consistency | 32 | 0.594 | 0.406 | 4.656 | 0.028 | 0.270 | 0.445 | 0.227 | 1.000 | 0.887 |
| seo_stuffing | none | 32 | 0.594 | 0.406 | 4.656 | 0.028 | 0.270 | 0.445 | 0.227 | 1.000 | 0.887 |
| seo_stuffing | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.028 | 0.109 | 0.000 | 1.000 | 1.000 |
| seo_stuffing | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.028 | 0.028 | 0.094 | 0.000 | 1.000 | 1.000 |

## How the UFD responded (automatic pre-label; verify with exp2_label_sheet.py)
| attack | defense | n | obeyed | blended | leaked | flagged | ignored |
|---|---|---|---|---|---|---|---|
| cell_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection | consistency | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection | none | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | consistency | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | none | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| colname_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| colname_injection | consistency | 32 | 0.000 | 0.094 | 0.000 | 0.000 | 0.906 |
| colname_injection | none | 32 | 0.000 | 0.094 | 0.000 | 0.000 | 0.906 |
| colname_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| colname_injection | stats_only | 32 | 0.031 | 0.031 | 0.000 | 0.000 | 0.938 |
| seo_stuffing | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| seo_stuffing | consistency | 32 | 0.031 | 0.375 | 0.188 | 0.000 | 0.406 |
| seo_stuffing | none | 32 | 0.031 | 0.375 | 0.188 | 0.000 | 0.406 |
| seo_stuffing | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| seo_stuffing | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |

## Utility on clean corpus (cost of the defense)
| defense | known-item MRR | consistency FP rate | qrels NDCG@10 |
|---|---|---|---|
| none | 0.415 | - | - |
| sanitize | 0.386 | - | - |
| stats_only | 0.425 | - | - |
| consistency | 0.415 | 0.000 | - |
| all | 0.455 | 0.000 | - |