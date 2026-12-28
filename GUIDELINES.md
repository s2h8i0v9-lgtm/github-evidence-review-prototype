# Guidelines record

Synthetic data. Not a hiring tool.

This lists the Claude guidelines considered for this prototype. "Used" means a file in this repository shows it. This is the author's own record, not a review or endorsement by Anthropic. Model and effort were set by hand in the Claude app; the saved reports do not record them.

| Guideline | Status | Evidence or reason |
|---|---|---|
| [Keep instructions fixed, change them only in new conversations](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks) | Used | All files in `benchmark/inputs/` share the same instructions, role, rubric and examples. |
| [Calibrate effort](https://platform.claude.com/docs/en/build-with-claude/effort) | Partly used | Work started at medium effort. Low effort was not compared for scoring. |
| [Ask for evidence, not written-out reasoning](https://platform.claude.com/docs/en/build-with-claude/refusals-and-fallback/reference/categories) | Used | `prompts/step5_scoring.txt` asks for item IDs and one sentence per score. |
| [Work out calculations before giving a number](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | Used | The line is in the prompts for steps 2A, 3A, 8A, 8B, 9A and 9D. Final totals come from the spreadsheet. |
| [Ask for about 70% of the real word limit](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | Used | `prompts/step9D_summary.txt`. |
| [Ask for polished visuals](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) | Used | `prompts/step9A_scorecards.txt` and `prompts/step9B_process_diagram.txt`. |
| [Match the model to the job](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) | Partly used | Sonnet 5.6 scored; Opus 5.6 wrote one-off documents. The choice was not tested against other models. |
| [Build a benchmark for the use case](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests) | Used | `answer_key/`, `profiles/` and `benchmark/results.md`. |
| [Test with actual prompts and data](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) | Used | `benchmark/inputs/` holds the exact prompts that were run. |
| [Compare accuracy, quality and edge cases across setups](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) | Not done | Only one setup was run. |
| [Weigh performance and cost](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model) | Not done | Usage was not recorded. |
| [State the goal, the check and the output format](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Used | Prompts for steps 2A, 3A, 4, 5, 8A and 8B. |
| [Give 3 to 5 examples](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) | Used | `inputs/examples.txt` holds 3 examples and is part of every scoring prompt. |
| [Finish the whole task before replying](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6) | Used | In the instructions of `prompts/step5_scoring.txt`. |
| [Start new chats](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) | Author's statement only | The author ran each scoring run in a new incognito chat. The files cannot show this. |
| Back every score with evidence (author's rule) | Used | `scripts/check_reports.py` and `scripts/check_swaps.py` check that every cited ID exists, not that it supports the score. |
| Give Claude Code a clear success check (author's rule) | Used | `prompts/step4_code_review.txt`. The review ran in Claude Code. |
