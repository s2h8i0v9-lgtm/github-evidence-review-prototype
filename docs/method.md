# How it was built and tested

**Synthetic data. Not a hiring tool.** [Back to the README](../README.md)

## Totals and ranking

- **Totals, tiers and ranking** were used to test the prototype. They made it possible to compare Claude's results with an answer key and to see whether a changed name moved the result. The role, weights and cut-offs were made for this test and were not validated.
- **The views leave them out.** The recruiter view, the job seeker view and the scorecards show levels, evidence and questions, with no total and no ranking. The totals remain in the test records, in [benchmark/](../benchmark/), [swap_tests/](../swap_tests/), [totals/](../totals/) and the answer key.
- **Known gap in the evidence:** no study was found that validates a single overall score for a GitHub profile. The search was not exhaustive.

Both views are written from the same scoring reports. The job seeker view shows every level and reason. The recruiter view shows a summary. The design leaves every decision to a named person. No hiring decision was made in this prototype.

## Workflow

Prompt files use the author's build step numbers: 2 rubric, 3 key and profiles, 4 code review, 5 scoring, 8 views, 9 visuals. Steps 6 and 7 were swap tests and the spreadsheet.

1. Claude drafted the role and rubric. The author approved the weights.
2. Claude wrote the answer key and 8 synthetic profiles: 5 ranked, 3 test-only.
3. The author, who comes from technical HR, reviewed and locked the key before scoring, and changed no levels. This was not an independent expert review.
4. Claude (in Claude Code) reviewed the code samples and recorded 30 findings. These were given to the scoring model as evidence. Some had requirement labels that differ from the rubric.
5. Claude (Sonnet 5.6, medium effort) scored each profile 3 times, in a new chat each time. It was never given the answer key.
6. Swap tests changed the name (with or without the pronouns), the city or the README language.
7. A spreadsheet applied the weights and calculated the final totals.
8. Claude (Opus 5.6, medium effort) wrote the recruiter view and the job seeker view from one report per profile (run 1). Both were corrected after checks. The totals and ranking they first showed were removed later.

## Role and rubric

The role is a fictional Forward Deployed AI Engineer (intermediate).

| ID | Requirement | Weight |
|----|-------------|-------:|
| R1 | Python engineering | 15 |
| R2 | LLM applications | 20 |
| R3 | Evaluation | 15 |
| R4 | Integration | 15 |
| R5 | Deployment | 20 |
| R6 | Technical communication | 15 |
| | **Total** | **100** |

- Each requirement is scored from level 0 to 4, or IE (insufficient evidence).
- For this test, a spreadsheet turned the levels into a total. A profile with three or more IE results gets no total.
- Tiers: Strong is 75 or more, Moderate is 50 to under 75, Limited is under 50. The author chose these cut-offs. They were not validated.
- The rubric tells the model not to score name, gender, location, school, Canadian experience, employer prestige, stars, followers or gaps in activity. Only name, pronouns, city and README language were tested.
- Choosing English or French is not scored. Text in other languages is not counted, which is a known limit.

## The two views

- **[Recruiter view](../views/recruiter_view.md):** a table of levels, evidence and unknowns per profile, 3 interview questions per profile, limits, and a line for the reviewer's name, decision and reason.
- **[Job seeker view](../views/job_seeker_view.md):** the same levels and reasons as the recruiter view's source reports, what already works, up to 3 improvements, and a playbook of shared gaps.

## Setup used

Sonnet 5.6 at medium effort for scoring, and Opus 5.6 at medium effort for the code review and both views. A comparison with a second setup was not run. Claude also drafted the README, the summary and the visuals. The model, the effort level, the use of a new chat for each run, and locking the key before scoring rest on the author's own record.

## Notes on the prompt files

The rubric prompt (2A) was edited after it was run. 3B is the version for profile E1; the other 7 profiles used a version edited for one profile. Some facts in the step 8 and 9 prompts were corrected later.
