
# Choosing Your Setup and Model

TubeCraft is a writing method, not a requirement to subscribe to several AI products. Start with one capable model in one project or workspace. Research, drafting, review, and packaging can stay in that chat.

## Choose the route, then the model

| Route | What the files do | What you supply |
|---|---|---|
| Folder-backed assistant | Read the active task SKILL.md and its linked references directly | Access to this repository, channel files, and task inputs; verify actual file reads |
| Native skill discovery | The application indexes supported skill metadata | Application-specific discovery configured for the active TubeCraft skill directories; verify in that application |
| Upload/read-only fallback | Supplied Markdown provides task context | The selected SKILL.md, all references it needs, and channel context; request missing linked text and report nothing saved |

A file named `../../tubecraft-humanizer/references/humanizer.md` can be read and applied without being installed as a native skill. Folder access, explicit reading, and native discovery are different mechanisms. Use the active TubeCraft entry skill and its linked task skills; when native discovery is unavailable, read their actual SKILL.md text directly and still verify file access. Never assume that a cloud chat can read a local path just because you typed it.

## Capability checklist

- Can the assistant access and read the actual TubeCraft files and your supplied sources?
- Can it hold the requested draft and necessary evidence without losing earlier sections?
- If the task needs fresh research, can it open the source pages, or will you supply excerpts?
- If the task needs file output or a scanner, are those tools available in this surface?
- Does its actual draft preserve meaning, match the voice anchor, and earn the promised payoff?

The last question requires reading the output. A product name, price, context-window claim, or scanner count cannot settle it.

## Start simple

Use your platform's current capable general-purpose or reasoning model for a complete first video. Give it the topic, sources, target length, output mode, and a real voice sample. Let it ask for essential gaps. Use the full Greenlight A-F review for a complete script.

For small edits, keep the request small: a title comparison, one unclear paragraph, or one hook. The relevant craft rules still apply, but a local edit does not require pretending that a whole script was freshly audited.

For long scripts, agree a section plan and word budget. Carry a compact continuity note with names, dates, open questions, and source references between sections. Never silently truncate a requested deliverable or assume every model has the same output ceiling.

## The review

The Greenlight review runs in the same session, right after the draft. Where the app can start a subagent (Claude Code, Codex, Cowork), the subagent reads the script cold with the brief and the Greenlight file. Otherwise the same chat runs it as its own step. Say which one ran. Do not invent a second reader or claim an automated scan listened to the script.

## If you change models or chats

Carry the files and a short handoff: current task, selected angle and payoff, source gaps, voice anchor, latest candidate, review findings, and rotation log. Confirm the new chat can access the required files and earlier context before continuing.

Keep the old candidate if you want to compare outputs. Judge source fidelity and spoken delivery separately. Record the model and date for your own test; do not turn one preferred result into a universal ranking.

## Troubleshooting by symptom

| Symptom | Next check |
|---|---|
| Generic script despite connected files | Ask which actual skill files and source passages it read |
| Pretends a link was researched | Supply the source text or enable the available research tools; mark the gap |
| Polished but robotic voice | Reopen the raw voice anchor, then diagnose the actual passage |
| Draft cuts off | Split by planned sections and preserve the continuity note |
| Native skill not found | Directly read the active task SKILL.md and follow its linked files. For native discovery, check the actual application configuration and current documentation |
| Too many instruction files compete | Keep one TubeCraft version active and remove redundant custom instructions |
| A feature differs from this guide | Check the current product documentation and your account's visible options |

## Current documentation

Source guide check date: 2026-09-13; not reverified during migration. Use current primary documentation to check account access, model availability, limits, and pricing. The retained links below may have moved.

- [OpenAI: build skills](https://learn.chatgpt.com/docs/build-skills)
- [OpenAI: projects and local folders](https://learn.chatgpt.com/docs/projects)
- [OpenAI: getting started with Work](https://learn.chatgpt.com/docs/get-started-with-work)
- [Claude Code: local sessions](https://code.claude.com/docs/en/overview)
- [Claude Cowork: Projects](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork)
- [Claude Cowork: local-folder availability](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile)

Use current application documentation for clicks and file placement. Use the active TubeCraft task skills for the writing work itself.


---
