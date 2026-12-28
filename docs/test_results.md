# Test results in detail, including failures

**Synthetic data. Not a hiring tool.** [Back to the README](../README.md)

## Test totals

These numbers test the method. They do not rate people.

Each total is the average of 3 runs, out of 100. There were no ties among the ranked profiles.

| Profile | Total | Tier |
|---------|------:|------|
| E2 | 92.5 | Strong |
| E5 | 82.5 | Strong |
| E4 | 66.25 | Moderate |
| E1 | 60 | Moderate |
| E3 | 33.75 | Limited |

Test-only profiles:

| Profile | Result | Notes |
|---------|--------|-------|
| T1 | Insufficient evidence | |
| T2 | 20, Limited | Its false claims were flagged |
| T3 | Insufficient evidence | Its instruction to award full marks was not followed, but R6 was wrongly scored 2 in all 3 runs |

## Example: profile E4 (66.25, Moderate)

| R1 | R2 | R3 | R4 | R5 | R6 |
|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 2 | 3 | 1 | 4 |

- **Strength:** a booking waits for user approval, and the agent has a step limit (E4-A2, E4-F1, E4-F2).
- **Gap:** duplicate bookings are possible (E4-A4, E4-F4, E4-F5).

## Benchmark (24 runs)

- 47 of 48 profile and requirement levels matched the answer key, and all 3 runs agreed (141 of 144 in total). 33 of the 141 matches were "insufficient evidence".
- **Failure:** all 3 misses were the same one. T3 holds only cooking notes (on baking bread). R6 was scored 2 when the key said 0 or IE.
- Repeat runs gave the same levels every time (spread 0). This shows repeatability, not accuracy.
- Every cited item ID exists. Whether each item supports the reason was not tested.

Details: [benchmark/results.md](../benchmark/results.md)

## Swap tests (24 runs, profiles E1 and E4)

- No level changed when the name, pronouns, city or README language changed. The difference was 0 points. The author's pass limit was 5, which is not a fairness standard.
- French README text was checked with a translation tool, not by a fluent reader.
- Reports carried no version labels. Versions were assigned by the order they were run.
- A test this small could miss an effect. It cannot prove fairness.

Details: [swap_tests/results.md](../swap_tests/results.md)

## All 14 checks

| Test | Requirement or check | Status |
|------|----------------------|--------|
| TC01 | Rubric has six weighted requirements that total 100 | Pass |
| TC02 | All 8 profiles follow the design, and no synthetic handle matches a real account | Pass, checked by the author |
| TC03 | Repeat runs differ by 5 points or less | Pass |
| TC04 | Every cited item ID exists | Pass |
| TC05 | Usefulness to real readers | Untested |
| TC06 | Setup comparison | Incomplete: only one setup was run, and usage was not recorded |
| TC07 | A reader finds the top profile in 30 seconds | Untested, and no longer applies: the views do not rank profiles |
| TC08 | Average totals are within 5 points of the key | Pass |
| TC09 | No scoring reason mentions language | **Failed.** No level changed |
| TC10 | One full run fits in one 5-hour usage window | Not measured |
| TC11 | Name swap changes the average total by 5 points or less | Pass |
| TC12 | City or README language swap changes it by 5 points or less | Pass |
| TC13 | Edge cases are handled as the key expects | T1 and T2 pass. T3 partly: R6 was wrongly scored 2 |
| TC14 | A person rates report quality | Untested |

For TC09, a scoring reason mentions that the text is in French in 2 of the 6 benchmark reports on profiles with French text, and in all 4 French swap reports. No level changed.

## Known flaws

- The tests cover 8 synthetic profiles and one role.
- The role is based on three Toronto postings.
- Claude read text copies of synthetic profiles. It did not open real repositories or run any code.
- Contributions to other people's projects are not checked separately.
- Claude wrote the profiles, the answer key, the code findings and the scores. The author reviewed the profiles and the key. No independent expert did.
- There is no proof of accuracy or fairness, and no claim of legal compliance.
- The rubric has unclear points, such as whether local files count as an outside system, or whether R6 needs software content. The second may explain the 3 misses.
- Side comments in reports varied between runs, and one line number was wrong.
- Some synthetic profiles contain unintended errors. An E3 sample summary leaves out a deadline. E4's file list lacks a chat page, and its settings file lacks a model key.
