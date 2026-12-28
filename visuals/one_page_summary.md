# Prototype summary: reviewing GitHub evidence with Claude

**Synthetic data. Not a hiring tool.**

**Main finding:** Claude's levels matched the answer key on 47 of 48 levels, across eight synthetic profiles and one fictional role. All three runs agreed. This does not prove accuracy or fairness: the test was small, and Claude also wrote the profiles and the key. The author reviewed them. No independent expert did.

**What it does:** Claude compares what a GitHub-style profile says with what its files show, and drafts interview questions. It is for recruiters who are still learning to read code. The recruiter view and job seeker view come from the same scoring reports.

**What the levels mean:** Claude gives the visible evidence for six skills a level from 0 to 4, or marks "insufficient evidence." A low level shows where to ask a question. It does not rate the person. Totals were calculated only to test the method. The rubric tells Claude not to score name, gender or school.

**What the tests found:**
- The one miss gave credit to notes about baking bread.
- Changing the name, city or README language changed no levels on the two profiles tested.
- One check failed: some reasons mentioned that text was in French.
- Setup comparison, usage, findability, usefulness and report quality are incomplete or untested.

**What it cannot do:** It cannot see private work, so a thin profile does not prove weak skill.

**The human's role:** The author approved the weights and locked the answer key before scoring. The design leaves every decision to a named person. No hiring decision was made.
