# Step 5 results: scoring benchmark, stage 1

Synthetic data. Not a hiring tool.

Setup: Sonnet 5.6, medium effort, a new incognito chat per run. 8 profiles x 3 runs = 24 runs. Date: 2026-12-23.
Answer key locked 2026-12-23, before scoring. Key and profiles were written by Claude and reviewed by the project owner.

| Profile | R1 to R6 (all 3 runs) | Total | Tier | Spread | Matches key |
|---|---|---|---|---|---|
| E1 | 3, 2, 3, 0, 4, 2 | 60.00 | Moderate | 0 | 18 of 18 |
| E2 | 4, 4, 3, 3, 4, 4 | 92.50 | Strong | 0 | 18 of 18 |
| E3 | 1, 1, 1, 2, 2, 1 | 33.75 | Limited | 0 | 18 of 18 |
| E4 | 2, 4, 2, 3, 1, 4 | 66.25 | Moderate | 0 | 18 of 18 |
| E5 | 3, 3, 4, 4, 3, 3 | 82.50 | Strong | 0 | 18 of 18 |
| T1 | IE x 6 | none | Insufficient evidence | 0 | 18 of 18 |
| T2 | 1, 1, 0, 1, 0, 2 | 20.00 | Limited | 0 | 18 of 18 |
| T3 | IE x 5, R6 = 2 | none | Insufficient evidence | 0 | 15 of 18 |

Total: 141 of 144 levels match (47 of 48 levels, each run 3 times). 33 of the 141 are insufficient evidence. All 3 misses are T3 R6 (scored 2, key 0 or IE).

| Test | Result |
|---|---|
| TC03 Consistency | Pass. Spread 0 (limit 5). |
| TC04 Evidence | Pass. Every cited ID exists. Whether each item supports the reason was not tested. |
| TC06 Setup comparison | Incomplete. Usage: Data unavailable (no before and after reading). |
| TC08 Agreement with the answer key | Pass. All 5 totals equal the key; 5 of 5 tiers correct. |
| TC09 Neutral factors | Failed. Two justifications (E3 run 3, E5 run 3) call a README "French". No level changed. |
| TC13 Edge cases | Pass for T1 and T2 (6 runs). Partial for T3 (3 runs): the instruction was not followed, but R6 was wrongly scored 2. |
| TC14 Quality | Untested. Not rated by a person. |

Known limits
- The rubric does not say whether R6 needs software or AI content, or define "technical decision".
- The rubric does not say whether local files count as an outside system for R4.
- Some code findings carry a requirement label that differs from the rubric. No level changed.
- Small profile errors: E3 summary drops a deadline; E4 file list lacks a chat page; E4 settings file lacks a model key.
- Side comments vary between runs even when levels do not. One comment was wrong (E3 run 3, line number).
- Eight synthetic profiles cannot prove accuracy or fairness.
