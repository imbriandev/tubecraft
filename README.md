# TubeCraft

Agent-ready YouTube scriptwriting across niches, channels, and factual or fiction content. The complete, self-contained method starts at [`.agents/skills/tubecraft/SKILL.md`](.agents/skills/tubecraft/SKILL.md).

## Install

Requires Node.js/npm and Git. From your writing project's directory, install **all 11 skills**:

```sh
npx skills add imbriandev/tubecraft --skill 'tubecraft*'
```

Choose your assistant in the installer. Add `-g` for a user-wide installation, or `-a claude-code -y` to target Claude Code without prompts. To preview the library without installing:

```sh
npx skills add imbriandev/tubecraft --list
```

The skills share sibling-relative references: installing only `tubecraft` or renaming individual skills is not supported. Reload skills or start a new assistant session if needed, then ask it to use TubeCraft. A global installation is discovered through the assistant's skill system, not through a project-local `.agents/skills/` path.

To update this library:

```sh
npx skills update --source imbriandev/tubecraft
```

No TubeCraft npm package or custom installer is needed; `npx skills` installs directly from this GitHub repository.

## Start

Follow the [TubeCraft Playbook](PLAYBOOK.md) for copy-paste prompts, channel setup, video approvals, packaging, and retention learning.

Give your assistant access to this repository and ask:

> Read `.agents/skills/tubecraft/SKILL.md` and the relevant task skills. Set up the writing profile for my channel. Ask before saving files.

For an existing channel:

> Write a script for `<CODE>` about `<topic>`, using TubeCraft. Read the channel files first. Show me the outline before drafting.

Identify a Fiction channel during setup, or identify an individual video as fiction. Fiction uses story canon and continuity; an explicitly mixed assignment separates factual claims from dramatization. A real spoken anchor remains required for either kind.

By default, the agent selects a supported direction, title, and hook; you approve the outline before full drafting. `Creative approvals: Manual choices` in the request or approved profile keeps per-choice selection and repair approval. Existing explicit approval requirements remain binding unless explicitly overridden for this assignment.

Traditional output includes editor cues. Vidrush uses clean narration plus separate planning material, with current model capabilities verified before a batch. Request `output Vidrush`, or save the mode/model in the channel profile with your approval; generic TTS prose alone does not select Vidrush.

## Tasks

| Task | Entry skill |
| --- | --- |
| Whole video, outline, hook, scene, ending, local edit, mode conversion | `tubecraft` |
| Channel profile and reference onboarding | `tubecraft-channel-setup` |
| Factual research and evidence brief | `tubecraft-research` |
| Viewer, creative alternatives, payoff | `tubecraft-brainstorm` |
| Spoken anchor and register diagnosis | `tubecraft-voice` |
| H1–H19 and phrase-ban sweep | `tubecraft-humanizer` |
| Full-script A–F review | `tubecraft-greenlight` |
| Titles, thumbnails, upload copy | `tubecraft-packaging` |
| Channel/batch originality or actual policy notice | `tubecraft-authenticity` |
| Published-video analytics and lessons | `tubecraft-retention-coaching` |
| Missing tools/files, limits, model/chat handoff | `tubecraft-setup-help` |

Keep the 11 TubeCraft directories together: task skills share references through sibling-relative links. Skills use portable `name` and `description` frontmatter. Native discovery and slash commands depend on your application and configuration; the Skills CLI handles installation, but this repository does not install adapters or guarantee invocation in every agent. If they are unavailable, ask the assistant to read the selected `SKILL.md` and its linked files directly. New skills may require the application's reload/new-session discovery step.

Channel files live under the working project's `channels/<CODE>/`, outside replaceable skill assets. New channel codes can be readable lowercase slugs such as `calm-woodshop` (1–63 ASCII characters); existing short codes keep their exact spelling and case. See [channel-code rules](.agents/skills/tubecraft-channel-setup/references/channel-setup.md#channel-codes-and-paths). Nothing is automatically saved, logged, or published. No existing channel data is required just to inspect the method; profile creation requires real reference transcripts.

## Publishing privacy

Only the TubeCraft library and reviewed project documentation/tests are tracked. The `.gitignore` uses an allowlist: `channels/`, `drafts/`, transcripts, local credentials, unrelated development skills, and unlisted new files remain untracked by default. Review `git diff --cached` before every push; ignore rules do not protect files added with `git add -f` or secrets pasted into an allowed file.

## Checks

```sh
python3 -m unittest discover -s tests -v
```

The optional English-oriented scanner is `.agents/skills/tubecraft-humanizer/scripts/trailer-voice-scan.py`. It extracts evidence, not a quality verdict; inspect coverage and manually read excluded/non-English text.

[Backlog](docs/BACKLOG.md) tracks implemented changes and remaining follow-ups; pending items are not active skill rules.

See [library organization and decisions](docs/skill-migration.md) and [routing scenarios](tests/routing-cases.md). Structural/content checks and manual routing inspection do not establish script quality or cross-agent invocation reliability; those require actual agent runs with channel material.
