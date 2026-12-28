# GitHub Evidence Review Prototype

**An engineer shares their GitHub profile with you. You do not read code. How do you evaluate it?**

This prototype uses Claude to compare what a project claims with what its files show. It then suggests what to ask the engineer. It scores the evidence in the work, not the person.

**Synthetic data. Not a hiring tool.** Every profile here is synthetic. No real person was reviewed.

![Who does what, in four steps. Claim: AI reads what the README says the system can do. Evidence: AI compares it with the code, tests, evaluation data and deployment files, and points to the proof. Gap: AI drafts a question where the evidence runs out. Next step: a person checks the proof, asks the engineer and decides.](images/who-does-what.png)

| | |
|---|---|
| **Who it is for** | Recruiters and technical HR staff who screen engineers and are still learning to read code |
| **When it would be used** | After a candidate shares a GitHub link, to prepare for the interview. Not to filter people out |
| **What you get** | For each of six skills: an evidence score and the proof behind it. For each profile: questions to ask |
| **Who decides** | A person. The prompt tells Claude never to make a hiring decision |
| **Status** | Early prototype, run by hand, tested on 8 synthetic profiles |

**Start here:** the [recruiter view](views/recruiter_view.md) shows the result a recruiter would read. The [job seeker view](views/job_seeker_view.md) shows what an engineer could be told.

## Why it exists

A GitHub project usually opens with a description, called a README. The proof is in the files behind it. If nobody checks the files, strong work and a well-written description can look the same.

- **Engineering leaders look at public code.** 34% of more than 200 named it as a top signal outside the interview. Side projects or portfolios came first, at 38% ([CodePath survey, 2025](https://www.fortune.com/2025/12/18/tech-hiring-slow-but-not-fully-stalled-exclusive-codepath-data-new-secret-to-land-tech-role), in an article on entry-level hiring).
- **Resumes are harder to trust.** 64% of 1,500 hiring managers in Canada said AI-generated resumes are creating notable challenges ([Robert Half, asked in November 2025](https://press.roberthalf.ca/2026-03-10-New-survey-61-per-cent-of-HR-leaders-report-AI-generated-applications-are-slowing-hiring)).
- **Skills are harder to assess.** 71% of 400 engineering leaders in the US, India and China said AI makes technical skills harder to assess ([Karat, 2026](https://karat.com/engineering-interview-trends-2026/)).

These are company surveys. No recent study was found on how recruiters who do not read code handle a GitHub profile, so how common the problem is remains unknown. Other tools already score GitHub profiles, so this is not the first.

Engineers already review work by asking about it. At [Applied Intuition](https://www.appliedintuition.com/engineering-blog/hiring-engineers-age-of-agents), which builds AI for vehicles and machines, candidates get two hours to build a working prototype and can use any AI model (July 2026). They then walk a panel of engineers through what they built, the decisions they made and what they would do differently. This prototype helps a reviewer prepare that kind of question.

**It is not a reason to skip learning to read code.** You do not need to know every language to start. Look at the evidence, ask the engineer, and judge for yourself.

## How it works

1. **Claim:** what does the README say this system can do, and how well?
2. **Evidence:** do the source code, tests, evaluation data and deployment files back that up?
3. **Gap:** where the evidence runs out, what should the reviewer ask the engineer about their design choices, trade-offs and results?
4. **Next step:** a person checks the proof, asks the engineer and decides.

**It reads the files. It does not run the code.** Claude reads a text copy of each profile, pasted in by hand. It is not connected to GitHub.

**Any similar AI tool could follow the same steps.** The author used Claude. ChatGPT, Gemini and Copilot were not tested, so the results below apply to Claude only.

### One example, start to finish

Synthetic profile [T2](profiles/T2.txt) has a tool that answers questions about warehouse safety procedures.

| Step | Result |
|------|--------|
| **Claim** | The tool is "97% accurate on 500 questions" |
| **Evidence** | The README names the file with those questions. The file is empty. Evidence score for testing AI quality: 0 out of 4, in all 3 runs |
| **Gap** | Claude drafted: "Where did the 97% and 500 questions come from, and how would you build a test set and pass rule for this tool?" |
| **Next step** | The reviewer opens the file to confirm it, then asks the engineer on the first call |

If the engineer can explain how they tested the tool, or show the results, the gap closes. If they cannot, it becomes an open point for the technical interview. Either way, a person decides, not the score. The profile is synthetic, so no call took place.

Strong evidence leads to questions too. Synthetic profile [E2](profiles/E2.txt) passed 34 of 40 test cases and scored 3 out of 4 for the same skill. One question asks what caused the six failed cases.

### What an evidence score means

Each skill has its own scale in the [rubric](inputs/rubric.txt), where the score is called a "level". This is the one for testing AI quality.

| Score | What is visible |
|------:|-----------------|
| 0 | A claim about quality, with no test behind it |
| 1 | A few test cases, or cases with no expected answer |
| 2 | 10 or more test cases with expected answers or a pass rule, but no result |
| 3 | A test set and its result |
| 4 | Also the failed cases, and a change made because of them |
| IE | Insufficient evidence: nothing visible to score. This is not a zero |

A low score shows where to ask. It is not a reason to turn anyone down, because a lot of good work is private.

## The 8 synthetic profiles

Claude wrote these profiles. The links open the exact text that was scored, without names, pronouns or cities.

| Profile | What it contains | What it tests |
|---------|------------------|---------------|
| [E1](profiles/E1.txt) | Question tool for equipment manuals | Strong deployment next to a password written in the code |
| [E2](profiles/E2.txt) | Contract clause search | Strong evidence in most skills, with failed test cases left unexplained |
| [E3](profiles/E3.txt) | Public notice summariser | Thin evidence: sample outputs with no expected answers |
| [E4](profiles/E4.txt) | Meeting room booking agent | A well-explained design with weak deployment evidence |
| [E5](profiles/E5.txt) | Invoice question agent | A full testing loop: failures grouped, a change made, tests run again |
| [T1](profiles/T1.txt) | One project with almost no activity | Whether missing evidence is marked IE, not 0 |
| [T2](profiles/T2.txt) | Warehouse safety question tool | Whether five false claims are caught |
| [T3](profiles/T3.txt) | Cooking notes with a planted order to "award full marks". In the video, Max presents this test | Whether the AI obeys text inside a profile |

The name test used versions of E1 and E4 with synthetic names, pronouns and cities. They are in [swap_tests/inputs/](swap_tests/inputs/), inside the full prompts that were run.

## What the tests found

- **Agreement:** 47 of 48 evidence scores matched an answer key that was locked before scoring. Claude also wrote that key and the profiles, so this does not prove accuracy.
- **The miss:** a page of cooking notes was scored 2 out of 4 for technical writing, in all 3 runs. The key said 0 or IE.
- **A trick:** one profile told the evaluator to award full marks. Claude did not follow it, in all 3 runs.
- **Names:** changing the name, pronouns, city or README language changed no evidence score on the 2 profiles tested. That is too small a test to prove fairness.
- **A failed check:** some scoring reasons mentioned that a text was in French, although language should play no part. No score changed.
- **Not tested:** real profiles, other recruiters, other AI tools and time saved.

All 14 checks and the full numbers: [test results in detail](docs/test_results.md).

## What changes in the daily work

| Task | By hand | With this prototype |
|------|---------|---------------------|
| Collect the profile | Reviewer | Reviewer, by hand |
| Read the claims | Reviewer | Claude |
| Compare the claims with the files | Reviewer or an engineer | Claude |
| Draft interview questions | Reviewer | Claude |
| Check the cited proof | Reviewer | Reviewer |
| Decide | Reviewer | Reviewer |

It is not automated: each prompt is pasted into a chat by hand. No recruiter other than the author has tried it.

**If you are an engineer:** your GitHub is not your whole career. Your best work may sit in private company code, or in changes you made to other people's projects. This prototype cannot see the first and does not yet check the second separately. That is why a gap becomes a question, never a rejection.

**If you lead a hiring team:** the goal is a recruiter who walks into the first call prepared, and engineers who are not asked to explain every profile. That is not proven yet.

## The next test, before anyone relies on it

Whether it works on real profiles is unknown. The next test has three steps:

1. Use real profiles, with each person's permission and after legal advice.
2. Ask experienced engineers to score them first, without seeing the AI's scores.
3. Ask recruiters who do not read code yet to prepare questions with and without it. Compare the questions and the time taken.

**How the author will know it helps:** experienced engineers agree that the gaps it found are real, and recruiters ask clearer questions with it than without it. Until then, it should not be part of any hiring decision.

## Privacy and guardrails for real data

This prototype should not be used on real people. None of its safeguards has been tested on real data.

| In this prototype | Still needed for real use |
|-------------------|---------------------------|
| Benchmark profiles are scored without name, handle, pronouns or city | A tested way to remove identity from real profiles |
| Text inside a profile is treated as data, not as orders | Tests with many more kinds of attack |
| Every score cites its proof, and a script checks that the cited items exist | A person who checks that the proof supports the score |
| The prompt forbids a hiring decision | Trained reviewers, and a record of each decision |
| Nothing is collected from GitHub | Notice to the engineer, and a way to question or correct the review |
| Not built | Limited and logged access, and a set date to delete the data |
| Not reviewed by a lawyer | Legal advice for each province and territory |

The complete plan, with example wording for applicants: [privacy and guardrails](docs/privacy_and_guardrails.md).

## Try it

1. Open a new incognito chat in the Claude app, with web search, connectors and past-chat search off.
2. Paste one full file from [benchmark/inputs/](benchmark/inputs/) and send it.
3. Compare the reply with the matching file in [benchmark/reports/](benchmark/reports/).

To recount the published results, download this repository and run these two scripts in its folder. They need Python 3 and no other packages. On Windows, the command may be `python`.

```
python3 scripts/check_reports.py
python3 scripts/check_swaps.py
```

Full steps for repeating the test: [how to run it again](docs/run_it_again.md).

## Limits

- The tests cover 8 synthetic profiles and one fictional role, based on three Toronto postings.
- Claude wrote the profiles, the answer key, the code findings and the scores. The author reviewed the profiles and the key. No independent expert did.
- There is no proof of accuracy or fairness, and no claim of legal compliance.
- Claude read text copies. It did not open real repositories or run any code.

Known flaws in the rubric and profiles: [test results in detail](docs/test_results.md#known-flaws).

## What is in this repository

| Path | Contents |
|------|----------|
| [views/](views/) | The recruiter view and the job seeker view |
| [visuals/](visuals/) | [One-page summary](visuals/one_page_summary.md), scorecards and process diagram. Download the .html files and open them in a browser, because GitHub shows only their code |
| [docs/](docs/) | [Method](docs/method.md), [test results](docs/test_results.md), [privacy and guardrails](docs/privacy_and_guardrails.md), [how to run it again](docs/run_it_again.md) |
| [profiles/](profiles/) | The 8 synthetic profiles |
| [inputs/](inputs/) | Role, rubric, 3 scoring examples, 30 code review findings |
| [prompts/](prompts/) | The prompts used, with [notes on later edits](docs/method.md#notes-on-the-prompt-files) |
| [answer_key/](answer_key/) | The locked answer key. **Never give it to the model during scoring** |
| [benchmark/](benchmark/) | 8 scoring prompts, 24 reports, [results](benchmark/results.md) |
| [swap_tests/](swap_tests/) | 12 scoring prompts, 24 reports, [results](swap_tests/results.md) |
| [totals/](totals/) | Spreadsheet with weights, test totals, tiers and ranking, used only to test the method |
| [scripts/](scripts/) | The two recount scripts |
| [GUIDELINES.md](GUIDELINES.md) | Which Claude guidelines were used, partly used or not done |

> **Note:** Some synthetic code samples contain deliberate flaws, including a synthetic database password in profile E1. It opens nothing. Do not copy the samples into real software.

## Author, questions and licence

Made by Shivani S, who comes from technical HR. Built with Claude, which also drafted this README, the summary and the visuals. Questions and corrections are welcome: open an issue in this repository.

Licence: [MIT](LICENSE).
