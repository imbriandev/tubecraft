# TubeCraft Backlog

Completed items below are implemented in the linked skills and playbook. Pending items are plans, not active writing instructions.

## Completed: titles and creative automation

- [x] Prefer 50–70-character display titles, with counted, explained exceptions rather than a hard cutoff. [Title formulas](../.agents/skills/tubecraft/references/title-formulas.md#working-and-final-titles) owns the rule; research, story planning, and packaging read it.
- [x] Require research's working-title stage to read the title library, keep the title beside the unchanged five-field brief, and carry a fitting selection into packaging without another selection round.
- [x] Default to Outline only: agent selects creative choices, user approves the outline, then the agent drafts and performs one bounded local repair round. Manual choices and stricter saved approvals remain available. [User control](../.agents/skills/tubecraft/references/scope-and-authority.md#user-control) owns the authority boundaries; creative delegation grants neither file writes nor publication.
- [x] Update setup/profile template, callers, and playbook; retain output mode/model for inheritance without rewriting existing channel files.

## Completed: audit follow-ups 7–8

- [x] Long-form preserves the narrator's spoken register while energy, pacing, and humor follow each approved emotional beat; no fixed joke ratio.
- [x] Scanner rate mode rejects zero/negative script lengths with input-error status; regression cases include -1, 0, and 1.

## Completed: readable channel slugs

- [x] New channel codes support lowercase kebab-case slugs of 1–63 ASCII characters, e.g. `calm-woodshop`; existing short codes keep their exact spelling and case without automatic migration. [Channel-code rules](../.agents/skills/tubecraft-channel-setup/references/channel-setup.md#channel-codes-and-paths) own validation and safe path handling.
- [x] Align setup, profile template, playbook, and README; add offline contract/privacy checks plus manual routing cases for external briefs, legacy codes, and unsafe paths. Actual-agent onboarding remains unverified.

## Pending

- Agree on per-video storage/versioning before enabling autosave. Existing draft paths are examples, not a standard; no files are relocated by these changes.
- Validate onboarding plus a representative short assignment with real channel transcripts. Offline contracts and scanner tests do not establish agent compliance or script quality.

Skipping outline approval, automatic logging, and publishing are outside this implementation.
