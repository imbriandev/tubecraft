# TubeCraft Skill Library

## Self-contained layout

The 11 TubeCraft skill directories contain the complete writing method, reference banks, Python helper, and channel-profile template. Keep these sibling directories together: each task links directly to the method material it needs. Production work and the offline test suite require no external source collection.

Task entrypoints define inputs, conditional references, completion criteria, and approval boundaries. The [method index](../.agents/skills/tubecraft/references/method-index.md) locates the detailed workflow sections; the [structure library](../.agents/skills/tubecraft/references/structures.md) locates the foundation, eight templates, and shared production guidance. Reference bodies retain detailed techniques, examples, caveats, and niche-specific rules instead of replacing them with generic summaries.

The [channel-profile template](../.agents/skills/tubecraft-channel-setup/assets/channel-profile-template.md) is a bundled asset. User channel folders remain project data, separate from replaceable skill files. Nothing in the method invents transcripts, source receipts, or analytics.

## Organization decisions

The library uses English agent-first instructions, task-specific descriptions, portable metadata, and TubeCraft branding. Named third-party craft attribution remains intact. Shared references are loaded when their branches apply rather than exposed as arbitrary independent skills. No installer, account integration, or multi-agent production framework is required.

[Scope and authority](../.agents/skills/tubecraft/references/scope-and-authority.md) selects guidance by niche, content kind, format, channel, and output mode. It preserves contextual differences rather than imposing a global writing style:

- General rehook cadence is 60–90 seconds. Other timing categories and explicit niche/channel exceptions remain distinct.
- Voice review allows natural variation in the anchor's register; a short sample is not an exhaustive grammar.
- Essay and Explainer have dedicated structure templates. Exposé and True Crime variants remain available.
- Visual pacing follows the applicable specialist and niche. Traditional versus Vidrush requirements are intentional branches.
- Final hooks stay under 100 words; longer examples are teaching material. Hard bans, quotation/name exceptions, and the sanctioned pivot remain explicit.
- Missing evidence differs from defects. A4/E4 exceptions and E1's factual 5-of-7 score retain their stated scope. A scoring ambiguity that changes the verdict requires a user decision.
- Title formulas and swipe examples are craft material, not verified performance research or a factual proof bank.
- Native discovery, direct file reading, and upload/read-only fallback are different access mechanisms. Actual application access must be verified; retained vendor documentation URLs are not freshly verified.

## Fiction

[Fiction applicability](../.agents/skills/tubecraft/references/fiction.md) governs explicitly Fiction channels and videos throughout foundations, brainstorm, drafting, review, host interpretation, and packaging.

Invented events, dialogue, numbers, and character experience are story material. Real locations alone do not activate factual verification. The five-field brief carries labeled story canon; real spoken anchors, structure, retention, Humanizer, originality, and narration length still apply. Fictional character experience is distinct from invented real-presenter credentials.

Review checks continuity, causality, motivation, planted clues, payoff, and promise. Factual-only checks are N/A with reasons; the factual E1 score does not become a fiction pass gate or an invented numerical fiction rubric. Copying, cloned plots, template repetition, and bulk duplication remain reviewable. Mixed briefs agree their factual/story boundary before drafting. Claims about research or tools actually used remain honest in every mode.

## Validation

Run `python3 -m unittest discover -s tests -v` from the repository root. Tests check portable metadata, local links, reference reachability, scoped contracts, scanner behavior, and the reference-body hashes in [skill-migration.json](skill-migration.json). Those hashes are a self-contained content baseline, not a dependency on another folder. Deliberate changes to a recorded reference require reviewing and updating its receipt.

[Routing scenarios](../tests/routing-cases.md) cover standalone tasks, full videos, fiction, mixed content, local edits, output modes, missing prerequisites, approval boundaries, and negative triggers. These are manual/future actual-agent acceptance cases, not automated LLM evaluation or proof of native invocation across applications.

No live channel script, actual retention graph, audio/render, current web policy/vendor validation, or publishing operation is certified by these offline checks. Actual writing quality needs a channel brief, source or story-canon material, and a real spoken anchor.
