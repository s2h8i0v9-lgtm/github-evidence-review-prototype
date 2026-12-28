**Synthetic data. Not a hiring tool.**

Written by Claude (Opus 5.6) from one of Claude's three scoring reports per profile (run 1), then corrected after checks. Totals were removed later, and the profiles were put in ID order. Comments varied between runs. "You" is a synthetic profile, not a real person.

**How to read these pages**
- Levels run from 0 to 4. Each level describes the visible evidence for one skill, not you as a person.
- "Not visible" means the evidence was not shown. It does not mean you failed.
- "What to improve" follows the gaps in your report. Where an action matches a rubric condition, I name the level. That is what the rubric asks for, not a guaranteed result.
- There is no overall score or rank.

# Part 1. Your pages

## Profile E1

### Your levels

| Requirement | Level | Justification | IDs |
|---|---|---|---|
| R1 Python engineering | 3 | `torquepage-qa` splits its code across five non-test files, has type hints or docstrings on 11 of 16 functions and configures a formatter, but a restructuring commit or pull request that states why is not visible (E1-A10 gives no reason). | E1-A1, E1-A2, E1-A10 |
| R2 LLM applications | 2 | Retrieved manual passages are put into a prompt and sent to a model, but none of the five listed controls is visible. | E1-A3, E1-F5 |
| R3 Evaluation | 3 | A set of 30 cases with expected answers and a pass rule has a numeric result (18 of 30, 60%), but failed cases listed by cause and a change linked to them are not visible. | E1-A4 |
| R4 Integration | 0 | `torquepage-qa` connects to a PostgreSQL database with the password written in the code (E1-A5), which sets that project to level 0, and no other repository shows a connection to an outside system. | E1-A5, E1-F1 |
| R5 Deployment | 4 | CI runs tests, releases to a hosted environment are shown, and the running service has both log statements and a response-time metric. | E1-A6, E1-A7, E1-A3 |
| R6 Technical communication | 2 | The project text says what the tool does and gives setup and reproduction steps, but a technical decision with its reason is not visible. | E1-A8, E1-A14 |

### What already works
1. You show a path from tests to a hosted release, with logging and a response-time metric (E1-A6, E1-A7).
2. You measure output quality with a stated pass rule and record the result even though it is 60% (E1-A4, E1-A16).
3. You give clear steps for setup and for reproducing a problem, and you list what does not work yet (E1-A8, E1-A14, E1-B5).

### What to improve
1. **R4: change the exposed database password first (synthetic example).**
   - **Change:** Replace the password first, because the old one can remain in the Git history after you delete the line. Then read the new one from an environment variable or secret store (E1-A5, E1-F1).
   - **What a reader would see:** Code that reads the password from the environment, and a setup step with a placeholder. The secret holds R4 at level 0. Once it is gone, the rubric looks for error handling, then a timeout or limited retries.
2. **R2: decide what happens when a step fails.**
   - **Change:** Skip the model call and show a clear message when no passage is found. Add a timeout and a status check to the model call (E1-A3, E1-F2, E1-F3). One log line suggests the model has already been asked with 0 passages on the hosted service (E1-A7).
   - **What a reader would see:** A test for a question with no matching passage, and one for a stalled model call. A path for empty retrieval is one of the five controls, and level 3 needs one.
3. **R3: explain the 12 failed cases.**
   - **Change:** Group them by cause, fix one cause, and rerun the set (E1-A4).
   - **What a reader would see:** A failure table, a linked change and a new result. The table and the linked change are the two level 4 conditions.

### What these levels do not mean
They cover only what your profile shows. Private and employer work is invisible here, and "not visible" is not proof of weak skill. The 0 for R4 comes from one exposed password. It does not measure everything you know about integration.

*Synthetic data. Not a hiring tool.*

---

## Profile E2

### Your levels

| Requirement | Level | Justification | IDs |
|---|---|---|---|
| R1 Python engineering | 4 | clausewren-search splits its code across seven non-test files with type hints or docstrings on 14 of 18 functions, configures ruff, and has a commit that restructures code and states why. | E2-A1, E2-A2, E2-A3 |
| R2 LLM applications | 4 | Retrieved clauses feed a model prompt, with two types of control shown: a defined path when retrieval returns nothing and source passages returned with answers. | E2-A4, E2-A10, E2-F1, E2-F2 |
| R3 Evaluation | 3 | A 40-case test set with expected clauses and a pass rule has a numeric result (34 of 40), but failed cases listed or grouped by cause, and a change linked to them, are not visible. | E2-A5 |
| R4 Integration | 3 | custledger-pull reads its key from the environment, checks response status, catches request errors and uses a timeout with limited retries, but a required-field or type check and duplicate-write protection are not visible. | E2-B1, E2-B4, E2-F3, E2-F4 |
| R5 Deployment | 4 | clausewren-search has CI that runs tests, a deploy step and log showing a hosted release, log statements in the code and a health check. | E2-A6, E2-A7, E2-A10, E2-A13 |
| R6 Technical communication | 4 | The README explains the project, gives setup steps and decisions with reasons, including a rejected alternative, and a review reply answers a question with a technical reason. | E2-A8, E2-A9 |

### What already works
1. When retrieval finds nothing, you don't call the model. You test this case and explain why (E2-A4, E2-A9, E2-A10, E2-F2).
2. A reader can follow a change from linting and tests to a hosted release, with a health check that the deploy script waits for (E2-A6, E2-A13, E2-A15).
3. You tie hybrid search and splitting on clause headings to concrete contract problems (E2-A8, E2-A11).

### What to improve
1. **R3: explain the six failed cases.**
   - **Change:** List each failure with its cause, fix one cause, and rerun the set. Also check whether the answer is correct, not only the clause number (E2-A5).
   - **What a reader would see:** A failure table, a commit that names the cause it fixes, and a before-and-after result. The table and the linked change are the two level 4 conditions.
2. **R4: check customer records before using them.**
   - **Change:** Validate the required fields, and decide whether a bad record is skipped, filled or stops the run (E2-B1, E2-F6).
   - **What a reader would see:** A validation step, a test with a missing billing section, and a log line that names the skipped record. A required-field check meets the level 4 condition.
3. **R2: check that each cited clause was retrieved.**
   - **Change:** Compare the clause number in the answer with the retrieved clauses, and define what the user sees if they don't match (E2-A4, E2-F5).
   - **What a reader would see:** A test in which a made-up clause number is caught. You are already at level 4, so this improves reliability, not the level.

### What these levels do not mean
They cover only what your profile shows. Private and employer work is invisible here, and "not visible" is not proof of weak skill. High levels are not a hiring decision either.

*Synthetic data. Not a hiring tool.*

---

## Profile E3

### Your levels

| Requirement | Level | Justification | IDs |
|---|---|---|---|
| R1 Python engineering | **1** | Each project defines functions, but each keeps its Python in one file, so a split across two or more non-test files is not visible. | E3-A1, E3-B1, E3-C1 |
| R2 LLM applications | **1** | `avis-condenses` sends a prompt to a model, but retrieval, a callable tool or an agent loop is not visible. | E3-A1, E3-F1 |
| R3 Evaluation | **1** | Three notices are shown with their outputs, which is fewer than 10 cases, with no expected answer or pass rule visible. | E3-A2 |
| R4 Integration | **2** | `heures-biblio` connects to a library API with no secret shown and catches connection errors, but a timeout or limited retry is not visible. | E3-B1, E3-F4, E3-F5 |
| R5 Deployment | **2** | `heures-biblio` has a container file and a CI workflow that builds the image, but a release to a hosted environment is not visible. | E3-B2, E3-B3 |
| R6 Technical communication | **1** | The READMEs say what each project does, but setup steps, a usage example or reproduction steps are not visible (E3-B4 says a branch name can be given, without showing how). | E3-A3, E3-B4, E3-C2 |

### What already works
1. Your library project has a container file, and CI builds it with a passing run on `main` (E3-B2, E3-B3).
2. Your library code is divided into short, clearly named functions (E3-B1, E3-F2).
3. You write down known limitations, such as ignored holiday hours and uneven summary length (E3-B11, E3-A8).

### What to improve
1. **R3: turn your sample notices into a real test set.**
   - **Change:** Use at least 10 notices. For each one, list the dates and facts the summary must include. Start with sample output 2, which leaves out the May 28 deadline for written comments (E3-A2).
   - **What a reader would see:** A file of cases with a pass rule, which is the level 2 condition, and a recorded pass count, which is the level 3 condition.
2. **R2: let a model use a tool or retrieved text where it helps.**
   - **Change:** For example, a small assistant could answer "Is my branch open on Sunday?" by calling your library hours lookup. Check its output against the hours returned (E3-A1, E3-F1).
   - **What a reader would see:** The tool definition, the call and a sample answer. A callable tool is the level 2 condition, and an output check is a control that counts toward level 3.
3. **R4: handle a slow or failing library service.**
   - **Change:** Add a timeout and a response status check to the request in `hours.py`, with a clear message for the user (E3-B1, E3-F4, E3-F5).
   - **What a reader would see:** The timeout in the code, and tests for a stalled service and an error reply. A timeout meets the level 3 condition.

### What these levels do not mean
They cover only what your profile shows. Private and employer work is invisible here, and a thin profile is not proof of weak skill. Low levels describe the visible evidence, not you.

*Synthetic data. Not a hiring tool.*

---

## Profile E4

### Your levels

| Requirement | Level | Justification | IDs |
|---|---|---|---|
| R1 Python engineering | **2** | Project A splits its code across six non-test Python files, but type hints or docstrings on at least half of the functions are not visible, since only 4 of 13 have them. | E4-A1, E4-A2, E4-A4 |
| R2 LLM applications | **4** | The model calls tools in an agent loop with two types of control, a six-step limit and human approval before a booking is sent. | E4-A2, E4-F1, E4-F2 |
| R3 Evaluation | **2** | There are 24 test requests with stated pass rules, but a numeric result for the set is not visible. | E4-A3 |
| R4 Integration | **3** | The booking API connection exposes no secret, catches errors, checks response status, and has a timeout and limited retries, but a check of required fields or protection against duplicate writes is not visible. | E4-A4, E4-F3, E4-F4, E4-F5 |
| R5 Deployment | **1** | Project A has automated tests and a Dockerfile, but a CI workflow that runs tests or builds the software is not visible. | E4-A1, E4-A5 |
| R6 Technical communication | **4** | The README explains the project, gives setup steps and gives the reason for rejecting a two-agent design, and the profile owner answers a reviewer's question with a technical reason. | E4-A7, E4-A15 |

### What already works
1. A booking the model proposes waits for user approval, and the loop has a step limit (E4-A2, E4-F1, E4-F2).
2. You explain design decisions clearly, including an alternative you rejected (E4-A7, E4-A15).
3. Your test requests cover ordinary bookings as well as missing details, past dates and unsupported requests (E4-A3).

### What to improve
1. **R4: prevent duplicate bookings.**
   - **Change:** Give each approved booking a unique reference that stays the same on retries, and remove an approval once it is used. If the booking API can't recognize repeats, check for an existing booking before retrying (E4-A4, E4-F4, E4-F5).
   - **What a reader would see:** Tests in which a lost reply and a double click on "Approve" each create only one booking. This meets the level 4 condition.
2. **R3: run the 24 requests and publish the result.**
   - **Change:** Record how many passed, whatever the number. The rubric does not score the size of the result (E4-A3).
   - **What a reader would see:** A results file with a pass count, which is the level 3 condition. Failures grouped by cause and a linked fix are the level 4 conditions.
3. **R5: add CI, then a hosted release.**
   - **Change:** Run your existing tests and build your Dockerfile on every change (E4-A1, E4-A5).
   - **What a reader would see:** A workflow file and its test results, which is the level 2 condition. A deployment step or log would then meet the level 3 condition.

**Also flagged:** E4-A2 describes a chat page with an "Approve" button, but the file tree in E4-A1 shows no HTML or JavaScript file. A README line saying where the page is built would clear this up.

### What these levels do not mean
They cover only what your profile shows. Private and employer work is invisible here, and "not visible" is not proof of weak skill. For example, you may already have run the 24 requests without publishing the result.

*Synthetic data. Not a hiring tool.*

---

## Profile E5

### Your levels

| Requirement | Level | Justification | IDs |
|---|---|---|---|
| R1 Python engineering | 3 | `supplier-invoice-sync` splits code across five non-test files, has type hints or docstrings on 12 of 15 functions and configures ruff, but a commit or pull request that restructures existing code and states why is not visible. | E5-B1, E5-B3, E5-B2 |
| R2 LLM applications | 3 | The model calls tools in an agent loop with one type of control, a schema check on tool arguments, while a second type is not visible. | E5-A1, E5-A2, E5-F4 |
| R3 Evaluation | 4 | A 60-case set with expected answers and a pass rule has numeric results (45, then 52 passed), failures grouped by cause and a prompt change linked to the date errors. | E5-A3, E5-A4, E5-A5 |
| R4 Integration | 4 | The portal and accounting connections show no secret, check response status, set a timeout and limited retries, check required fields on received data and protect writes against duplicates. | E5-B3, E5-B4, E5-F1, E5-F2, E5-F3 |
| R5 Deployment | 3 | CI runs tests and releases to a hosted job, and the code has log statements, but a health check, metric, alert or dashboard is not visible. | E5-B5, E5-B6, E5-B8, E5-B9 |
| R6 Technical communication | 3 | The text says what the projects do, gives setup steps and explains decisions with reasons, but a rejected alternative or a reply to another person is not visible. | E5-A7, E5-B7, E5-B14 |

### What already works
1. Your evaluation runs the full cycle: test set, failure analysis, change and rerun (E5-A3, E5-A4, E5-A5).
2. Your integration handles timeouts, retries, incomplete rows and repeated writes (E5-B3, E5-B4, E5-B14).
3. Tests and a lint check must pass before the automated production deploy (E5-B2, E5-B5, E5-B8).

### What to improve
1. **R2: limit the agent loop and handle failed tool calls.**
   - **Change:** Add a step, time or cost limit. Catch failed schema checks and tool errors, which currently end the run (E5-A1, E5-A2, E5-F5, E5-F6).
   - **What a reader would see:** The limit in `answer()`, plus tests showing what the user gets when the limit is reached or a tool fails. Either one adds the second type of control that level 4 needs.
2. **R5: make a failed or missed sync noticeable.**
   - **Change:** Add an alert or health check to the scheduled job (E5-B5, E5-B6).
   - **What a reader would see:** The alert configuration and a short README note on what triggers it. With your existing log statements, this meets the level 4 conditions.
3. **R6: record an option you rejected.**
   - **Change:** Add a real alternative you considered and why you decided against it (E5-A7, E5-B7).
   - **What a reader would see:** A short "Alternatives considered" section. A reply that answers someone's question with a technical reason also meets the level 4 condition.

### What these levels do not mean
They cover only what your profile shows. Private and employer work is invisible here, and "not visible" is not proof of weak skill. The rubric tells the model to ignore activity gaps, but this was not tested. It also says English and French count equally. One of your three reports mentioned French in a reason. No level changed.

*Synthetic data. Not a hiring tool.*

---

# Part 2. Playbook: gaps shared by 2 or more profiles

The examples are illustrations of what better evidence looks like. Use them only for work you have really done.

| Shared gap | Profiles | Example of better evidence |
|---|---|---|
| **R3:** Failed test cases are not explained or linked to a change | E1, E2 | A table with the columns "case, expected, actual, cause", and a commit that says "Split tables by row to fix the wrong-passage failures" with the rerun result |
| **R3:** No evaluation result is recorded | E3, E4 | A `results.md` file with the run date, code version, number of cases, number passed and the command to rerun it |
| **R2 and R4:** A failed or stalled step has no defined path | E1, E3, E4 (E4-F6, E4-A14), E5 | A test that simulates a timeout and confirms the user sees "The service is not responding. Try again later." |
| **R2:** Model output is not checked | E1, E2, E3 | A check that every date or clause number in the output appears in the source text, with a test in which a wrong one is caught |
| **R4:** Received data is not checked for required fields | E2, E4 | A typed record model, and a test in which a record with no ID is skipped and logged |
| **R5:** No hosted release is visible | E3, E4 | A deploy step that runs after tests pass, with a log showing the released version |
| **R1:** No restructuring change that states why | E1, E5 | A pull request that says "Moved database code out of `app.py` so it can be tested without the model" |
| **R6:** Decision records are incomplete: E1 shows no decision with a reason, and E5 shows no rejected alternative | E1, E5 | A README note: "We chose keyword search because part numbers need exact matches. We rejected fine-tuning because the manuals change often." |

Synthetic data. Not a hiring tool.
