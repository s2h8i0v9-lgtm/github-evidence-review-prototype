**Synthetic data. Not a hiring tool.**

## Recruiter view: 5 synthetic AI engineer profiles

Written by Claude (Opus 5.6) from one of Claude's three scoring reports per profile (run 1), then corrected after checks. Totals and ranking were removed later, and the profiles were put in ID order. Comments varied between runs.

All five profiles show code that puts a language model to use, but each leaves a question about what happens when something goes wrong. Measuring AI output quality also varies: only E5 shows failed test cases grouped by cause and a change linked to them.

### Levels and evidence

Profiles are listed by ID, not by result. Levels run from 0 to 4 and describe the visible evidence for one skill, not the person. A low level shows where to ask a question.

R1 Python engineering, R2 LLM applications, R3 Evaluation, R4 Integration, R5 Deployment, R6 Technical communication.

| Profile | R1 | R2 | R3 | R4 | R5 | R6 | Top strength | Main gap |
|---|---|---|---|---|---|---|---|---|
| E1 | 3 | 2 | 3 | 0 | 4 | 2 | Tests lead to a hosted release, with logging and a response-time metric (E1-A6, E1-A7) | A database password is written in the code (E1-A5, E1-F1) |
| E2 | 4 | 4 | 3 | 3 | 4 | 4 | When the search finds nothing, the model is not called; this is tested and explained (E2-A4, E2-A9, E2-A10, E2-F2) | Nothing confirms that the clause number in an answer matches a retrieved clause (E2-A4, E2-F5) |
| E3 | 1 | 1 | 1 | 2 | 2 | 1 | The library project has a container file, and an automated build passed (E3-B2, E3-B3) | No expected answers, pass rules or recorded results are visible (E3-A2) |
| E4 | 2 | 4 | 2 | 3 | 1 | 4 | A booking waits for user approval, and the agent has a step limit (E4-A2, E4-F1, E4-F2) | Duplicate bookings are possible (E4-A4, E4-F4, E4-F5) |
| E5 | 3 | 3 | 4 | 4 | 3 | 3 | Quality testing runs from a defined test set to failure analysis, a change and a rerun (E5-A3, E5-A4, E5-A5) | The agent has no step, time or cost limit, and no path for a failed tool call (E5-A1, E5-F5, E5-F6) |

### E1

**What the evidence shows:** A tool that answers questions from equipment manuals has automated tests, hosted releases, logs and a response-time metric (E1-A3, E1-A6, E1-A7). It passed 18 of 30 test cases (60%), and that result is recorded openly (E1-A4, E1-A16). The exposed password sets Integration to level 0 under the rubric (E1-A5, E1-F1).

**What is unknown:**
- Whether the password is still in use, and how E1 usually manages credentials.
- What caused the 12 failed cases (E1-A4).
- What users see when no passage matches or the model service stalls. The model is still asked when no passage matches, and a log line suggests this has happened (E1-A3, E1-A7, E1-F2, E1-F3).

**Interview questions**
1. How would you replace the database password in the running service, and how would you supply credentials from then on? (E1-A5, E1-F1)
2. What should a maintenance worker see when no manual passage matches, or when the model service stalls or returns an error? (E1-A3, E1-F2, E1-F3)
3. What caused the 12 failed cases, how would you find out, and what would you change first? (E1-A4)

### E2

**What the evidence shows:** A contract search tool returns source passages with its answers (E2-A4, E2-A10, E2-F1). It passed 34 of 40 test cases (E2-A5). It also has automated tests, a hosted release and a health check (E2-A6, E2-A13).

**What is unknown:**
- Why six cases failed, and whether the answers themselves were correct. The pass rule checks only the cited clause number (E2-A5).
- How the customer record import should treat incomplete records. A missing field would stop it partway (E2-B1, E2-F6).

**Interview questions**
1. What caused the six failed cases, what would you change first, and did the current version produce the 34 of 40 result? (E2-A5)
2. If the model cites a clause that was not retrieved, or gives no number, what should the user see, and how would you build that? (E2-F5)
3. If a customer record has no billing section, should the export skip it, leave a blank or stop? How would the person running it find out? (E2-F6)

### E3

**What the evidence shows:** One project summarizes notices with a model (E3-A1, E3-F1). Another gets data from a library service, catches connection errors and has an automated build (E3-B1, E3-B2, E3-B3). Known limitations are written down (E3-B11, E3-A8).

**What is unknown:**
- How often summaries miss key details. Three samples are shown. One omits the May 28 deadline for written comments, and another omits the start and end times of a street closure (E3-A1, E3-A2).
- Whether E3 has built anything with document retrieval, tools or agents. None is visible (E3-A1, E3-F1).
- How someone else would set up the projects. No setup steps are visible (E3-A3, E3-B4, E3-C2).

**Interview questions**
1. One summary leaves out a comment deadline. How would you test for missing dates across many notices, and what would count as a pass? (E3-A2)
2. What happens if the library service stalls or replies with an error, and what would you change? (E3-B1, E3-F4, E3-F5)
3. How would someone new set up and run the notice summarizer, and what would you add to the README to help them? (E3-A1, E3-A3)

### E4

**What the evidence shows:** A booking assistant has a six-step limit and asks for human approval before it sends a booking (E4-A2, E4-F1, E4-F2). The README explains why a two-agent design was ruled out, and E4 answers a reviewer with a technical reason (E4-A7, E4-A15). There are 24 test requests with pass rules (E4-A3).

**What is unknown:**
- Whether the 24 requests were ever run. No result is visible (E4-A3).
- Whether the project has run beyond a local setup. Automated tests and a Dockerfile are visible, but a workflow that runs them automatically and a hosted release are not (E4-A1, E4-A5).
- Where the chat page with the "Approve" button is built. It is described in E4-A2, but no web page file appears in E4-A1.

**Interview questions**
1. If a booking is created but the reply is lost, what happens next? How would you prevent a second booking, including from a double click on "Approve"? (E4-F4, E4-F5)
2. Have you run the 24 requests? If so, how many passed, why did any fail, and what did you change? (E4-A3)
3. What would it take to move this from a local Docker run to a hosted service, and how would you know if the booking system were unreachable? (E4-A5, E4-A6, E4-A14, E4-F6)

### E5

**What the evidence shows:** On a 60-case test set, passes went from 45 to 52 after a prompt change linked to date errors (E5-A3, E5-A4, E5-A5). The invoice integration handles timeouts, retries, incomplete rows and repeated writes (E5-B3, E5-B4, E5-B14). Tests must pass before the automated release (E5-B2, E5-B5, E5-B8).

**What is unknown:**
- How anyone would learn that the scheduled job had failed. Logs are visible, but a health check or alert is not (E5-B5, E5-B6).
- Whether the date fix works beyond the 60 cases (E5-A3, E5-A5).
- How E5 weighs alternatives or answers a colleague's technical question. Neither is visible.

**Interview questions**
1. What happens if the model keeps requesting tools, or sends a tool invalid inputs, and what would you change? (E5-A1, E5-A2, E5-F5, E5-F6)
2. If the scheduled sync failed or stopped overnight, how would someone find out? (E5-B5, E5-B6)
3. The rerun result appears in a commit message. How would you confirm it, and test the date rule on questions outside the 60 cases? (E5-A3, E5-A5)

### Limits

- **Private work is invisible.** Employer or client code may never appear on GitHub. "Not visible" does not mean "cannot do", and low public activity is not a weakness.
- **Some of the role is not scored.** Client discovery, stakeholder management and project leadership need a conversation.
- **Authorship is uncertain.** A repository cannot fully show who wrote the code, what help they had or how well they understand it.
- **Levels describe visible evidence, not ability.** All three scoring runs gave the same levels. That does not show the levels are correct.

**How this page was made:** The table uses the first strength and first gap in each report. Some questions were reworded in plainer language.

**Reviewed by:** ____  **Decision and reason:** ____

**Synthetic data. Not a hiring tool.**
