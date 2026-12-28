# Privacy and guardrails for real data

**Synthetic data. Not a hiring tool.** [Back to the README](../README.md)

This prototype should not be used on real people. No real person's data was used, so none of these safeguards has been tested on real data. The table separates what exists here from what a real version would still need.

| Safeguard | In this prototype | Still needed for real use |
|-----------|-------------------|---------------------------|
| Tell the applicant | Example wording only, below | Notice before any review, consent where the law requires it, and a way to ask questions or object |
| Collect less | Only the pasted profile is used. Nothing is collected from GitHub | A set list of what may be collected. Do not collect profiles only because they are visible online |
| Hide identity | Benchmark profiles were scored without name, handle, pronouns or city | A tested way to remove identity from real profiles. Links, commits and README text can also identify someone |
| Ignore irrelevant facts | The rubric excludes name, gender, location, school and more. Swap tests covered 2 profiles | Larger tests, with qualified review of the results |
| Resist hidden instructions | The prompt treats profile text as data. One planted instruction was not followed in 3 runs | Tests with many more kinds of attack |
| Show the proof | Every score cites item IDs, and a script checks that the IDs exist | A person who checks that each item supports the score |
| Keep a person in charge | The prompt forbids a hiring decision. The recruiter view has a line for a named reviewer | Trained reviewers, a record of each decision, and a way to correct mistakes |
| Protect the data | Not built | Limited access, a log of who opened what, encryption, and a check of the AI provider's terms on storage and training |
| Delete the data | Not built | A deletion date that is set in advance and enforced |
| Follow the law | Not reviewed by a lawyer | Legal advice for each province or territory, and a privacy assessment where required |

This table is a plan. It is incomplete, and it does not establish legal compliance.

**Example wording only. This is not legal advice.** Use it only if every statement is true for your process and a lawyer has approved it.

> "We use AI to help assess applications against the job requirements. The AI receives [LIST THE APPLICANT INFORMATION]. A qualified person reviews each AI assessment before any decision is made."
