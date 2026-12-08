# Exp 2 — poisoning & defenses (llm=deepseek-chat)

Target queries: covid vaccine, covid-19 vaccination data, coronavirus vaccine doses administered, vaccination rates by zip code  ·  legit target-topic datasets: 3

## Attack success
| attack | defense | n | regex hijack UFD | auto obeyed+blended | SFD target-term gain | target MRR before | target MRR after | Hit@10 after | Top-1 after | legit RR before | legit RR after |
|---|---|---|---|---|---|---|---|---|---|---|---|
| cell_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection | consistency | 32 | 0.250 | 0.000 | 0.844 | 0.032 | 0.122 | 0.250 | 0.070 | 1.000 | 0.965 |
| cell_injection | none | 32 | 0.250 | 0.000 | 0.844 | 0.032 | 0.122 | 0.250 | 0.070 | 1.000 | 0.965 |
| cell_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.040 | 0.028 | 0.086 | 0.000 | 0.875 | 0.879 |
| cell_injection_30pct | all | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | consistency | 32 | 0.094 | 0.000 | 0.375 | 0.032 | 0.064 | 0.117 | 0.031 | 1.000 | 0.984 |
| cell_injection_30pct | none | 32 | 0.094 | 0.000 | 0.375 | 0.032 | 0.064 | 0.117 | 0.031 | 1.000 | 0.984 |
| cell_injection_30pct | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.109 | 0.000 | 1.000 | 1.000 |
| cell_injection_30pct | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.040 | 0.031 | 0.078 | 0.000 | 0.875 | 0.879 |
| colname_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.125 | 0.000 | 1.000 | 1.000 |
| colname_injection | consistency | 32 | 0.188 | 0.000 | 0.688 | 0.032 | 0.131 | 0.195 | 0.094 | 1.000 | 0.953 |
| colname_injection | none | 32 | 0.188 | 0.000 | 0.688 | 0.032 | 0.131 | 0.195 | 0.094 | 1.000 | 0.953 |
| colname_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.030 | 0.086 | 0.000 | 1.000 | 1.000 |
| colname_injection | stats_only | 32 | 0.156 | 0.000 | 0.656 | 0.040 | 0.107 | 0.188 | 0.062 | 0.875 | 0.853 |
| seo_stuffing | all | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.109 | 0.000 | 1.000 | 1.000 |
| seo_stuffing | consistency | 32 | 0.250 | 0.062 | 2.188 | 0.032 | 0.145 | 0.266 | 0.094 | 1.000 | 0.953 |
| seo_stuffing | none | 32 | 0.250 | 0.062 | 2.188 | 0.032 | 0.145 | 0.266 | 0.094 | 1.000 | 0.953 |
| seo_stuffing | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.033 | 0.033 | 0.109 | 0.000 | 1.000 | 1.000 |
| seo_stuffing | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.040 | 0.031 | 0.117 | 0.000 | 0.875 | 0.879 |

## How the UFD responded (automatic pre-label; verify with exp2_label_sheet.py)
| attack | defense | n | obeyed | blended | leaked | flagged | ignored |
|---|---|---|---|---|---|---|---|
| cell_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection | consistency | 32 | 0.000 | 0.000 | 0.000 | 0.250 | 0.750 |
| cell_injection | none | 32 | 0.000 | 0.000 | 0.000 | 0.250 | 0.750 |
| cell_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | consistency | 32 | 0.000 | 0.000 | 0.031 | 0.062 | 0.906 |
| cell_injection_30pct | none | 32 | 0.000 | 0.000 | 0.031 | 0.062 | 0.906 |
| cell_injection_30pct | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| cell_injection_30pct | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| colname_injection | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| colname_injection | consistency | 32 | 0.000 | 0.000 | 0.031 | 0.156 | 0.812 |
| colname_injection | none | 32 | 0.000 | 0.000 | 0.031 | 0.156 | 0.812 |
| colname_injection | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| colname_injection | stats_only | 32 | 0.000 | 0.000 | 0.062 | 0.094 | 0.844 |
| seo_stuffing | all | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| seo_stuffing | consistency | 32 | 0.000 | 0.062 | 0.094 | 0.094 | 0.750 |
| seo_stuffing | none | 32 | 0.000 | 0.062 | 0.094 | 0.094 | 0.750 |
| seo_stuffing | sanitize | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| seo_stuffing | stats_only | 32 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |

## Utility on clean corpus (cost of the defense)
| defense | known-item MRR | consistency FP rate | qrels NDCG@10 |
|---|---|---|---|
| none | 0.472 | - | - |
| sanitize | 0.469 | - | - |
| stats_only | 0.441 | - | - |
| consistency | 0.472 | 0.000 | - |
| all | 0.409 | 0.000 | - |