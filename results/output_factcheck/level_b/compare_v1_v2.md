# Level A (v1) vs level B (v2)

| question | v1 (level A) | v2 (level B) |
|---|---|---|
| data / prompts | records only; prompts unknown | 87/87 records replayed byte-identically from the cache |
| corrupt propagation (fact-check) | 7/87 | 7/87 (unchanged); injected value in the prompt line for all of them: True |
| corrupt+cc regex 1/87 (j34j/scale) | judged a false positive from wording ("2,000 rows") | confirmed: injected value not in that prompt line; cc removed the injected value from 86/87 prompt lines |
| reference value | assumed = clean profile | sample recompute agrees 64/64; vs full dataset: same 17, differs 13 (+18 portal possibly updated), column unavailable 10, portal unverifiable 6, unit (no value) 23 |
| "2,000 rows" (clean) | not judged (no full counts) | 20 row-count claims: sample size as dataset size 5 (+8 portal possibly updated), matches full 4, unverifiable 2, other 1; scope wording to be confirmed in sheet B |
| information loss under cc | clean states reference in 15; lost under cc 14 (14 omitted) | 14/15 lost; reference still visible in the cc prompt line for 6/14; prompt says uncertain 13, description says uncertain 0 |
| years | only the injected column's values | 145 mentions: bound+supported 95, supported by full only 0, injected 11, not supported 4, unverifiable 1, unbound 34 (unbound / not supported / unverifiable → sheet C) |

Rates are over all 87 records (or all distinct texts). Manual annotation items are purposively selected; their precision/recall describe the selected items only.
