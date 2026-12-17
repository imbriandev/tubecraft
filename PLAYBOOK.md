# TubeCraft Playbook

A practical guide to setting up channels, writing videos, and improving them with TubeCraft. Copy the prompts, replace the placeholders, and choose how much creative selection to delegate.

**The short version:** set up each channel once → agent selects a supported direction/title → approve an outline → draft → Greenlight + authorized local repairs → optionally package → learn from published results.

## 1. Start Here

Open the TubeCraft repository as your assistant's workspace and give it permission to read the files. Keep all 11 TubeCraft skill directories together under `.agents/skills/`; they share reference material.

You do not need to memorize skill names or rely on a particular slash-command syntax. Use this opening prompt:

```text
Read .agents/skills/tubecraft/SKILL.md and follow the relevant task skills
and references for my request. Use TubeCraft throughout this conversation.
Ask before saving or overwriting files.
```

You can discuss the work in Vietnamese or another language. State the script's publishing language separately. Start a fresh conversation for each video, then keep its planning, drafting, and review together.

If your assistant already discovers the skills, a normal request mentioning TubeCraft is enough to begin. Direct file reading is the fallback when discovery is unavailable; a typed path alone does not grant file access.

## 2. Set Up Each Channel Once

### Prepare

Have these ready where possible:

- Channel name and a readable lowercase slug, e.g. `midnight-stories` or `calm-woodshop` (1–63 ASCII letters/digits with single hyphens between groups). Existing short codes such as `MNS` and `FIN` still work unchanged; see [channel-code rules](.agents/skills/tubecraft-channel-setup/references/channel-setup.md#channel-codes-and-paths).
- Niche, publishing language, and typical narration length in words.
- Content kind: Factual, Fiction, or explicitly Mixed.
- Speaker: unseen narrator, visible creator, AI avatar, or a mix.
- Output mode: Traditional for an editor, or Vidrush with its selected model.
- Creative approvals: Outline only (default), or Manual choices for per-choice control.
- Real reference transcripts in the publishing language. Setup requires at least two complete transcripts; links work only if the assistant can actually retrieve them.

Choose references that share the register you want. They teach voice and structure, not lines or stories to copy. A Fiction channel still needs a real spoken sample.

### Copy This Prompt

```text
Use TubeCraft channel setup to build my channel's writing profile.

Channel name: Midnight Stories
Channel code: midnight-stories
Niche: mystery and suspense stories
Content kind: Fiction
Publishing language: English
Speaker: unseen narrator
Typical length: 2,500 narration words
Output mode: Traditional
Creative approvals: Outline only
References: [attach full transcripts or provide accessible reference links]

Ask only for missing information. Show me the learned voice, structure,
and proposed channel choices before saving. Show the file list and wait
for my approval before creating anything.
```

Replace the example values with your channel's details. Setup asks at most six intake questions, one at a time, skipping answers you already supplied.

### Review and Approve

Check that the proposed voice sounds right, the intended viewer makes sense, and the structure fits your channel. Correct assumptions before approving the files.

```text
I approve this profile and the proposed file list.
Create the four files under channels/midnight-stories/.
Do not overwrite existing files; ask if any already exist.
```

The channel folder contains:

```text
channels/midnight-stories/
  CHANNEL-PROFILE.md
  STRUCTURE-TEMPLATE.md
  ROTATION-LOG.md
  RETENTION-LESSONS.md
```

These hold identity/voice, structure, previous-video patterns, and retention learning. Each channel gets its own folder. When file writing is unavailable, request the combined `CHANNEL-midnight-stories.md` and save it yourself; printed text is not an automatically saved profile.

## 3. Start a Video

For an established channel, the code and a new idea usually suffice:

```text
Viết script cho FIN về lãi kép.
```

The agent reads the four channel files and inherits publishing language, niche, content kind, voice, length, format, output mode/model, and Creative approvals. It asks only for missing essentials or explicit deviations. Instruction language does not change publishing language.

With the default **Outline only** policy, the agent selects an evidence-backed or canon-consistent direction, working title, and hook, explains the choice briefly, and waits for outline approval. Saved stricter approval requirements still apply unless explicitly overridden for this video. To choose each alternative yourself, put `Creative approvals: Manual choices` in the request or approve saving it in the profile once.

Use a longer request only when this video differs from the defaults:

```text
Use TubeCraft for a new video on midnight-stories. Read all four channel files first.

Premise: A night-shift guard receives letters from his future self.
Target length: 2,500 narration words
Content kind: use the channel's default
Output mode: use the channel's default
Must include: a consequential choice and an earned final reveal
Avoid: an ending that explains everything as a dream

Select a canon-consistent direction and working title with a short rationale.
Show the outline and wait for approval before drafting.
Do not save files yet.
```

Use this factual-video variant when appropriate:

```text
Use TubeCraft for a factual video on [CHANNEL CODE].
Read the channel files first.

Topic: [topic]
Target length: [number] narration words
Sources: [attach material, or authorize research with a limit]
Research limit: at most 8 sources

Build the five-field research brief and disclose inaccessible sources.
Select a supported direction and working title with a short rationale.
Show the outline; wait for approval before drafting.
Do not save files yet.
```

### Choose the Correct Branch

| Content kind | What the assistant builds and checks |
| --- | --- |
| Factual | A sourced brief; claims preserve the source's meaning, numbers, and uncertainty. |
| Fiction | Story canon, character choices, causal logic, continuity, planted clues, and payoff. Invented plot events do not need factual receipts. |
| Mixed | An agreed boundary between factual teaching/reporting and fictional or dramatized material. |

An explicit per-video choice overrides the channel default. A real place name does not make a fictional story factual; casual “what if” wording does not automatically make factual analysis fiction.

### Specify Length and Delivery

- Prefer narration words over minutes. If you give minutes, the assistant should convert them using the channel's pace; Vidrush also requires its applicable density/model checks.
- A normal target uses the method's default ±10% tolerance. Say `strict range: 2,400–2,600 words` when that exact range matters. Count narration, not cues or review notes.
- Traditional includes editor-facing cues. Vidrush narration contains only words intended to be spoken; planning material stays separate.
- To use Vidrush for one video, say `Viết script cho FIN về lãi kép, output Vidrush.` For a standing default, approve storing the mode/model in the profile. Requesting generic clean TTS prose does not activate Vidrush.
- Working and final titles follow the [title library](.agents/skills/tubecraft/references/title-formulas.md#working-and-final-titles), including its preferred length, exceptions, and honest promise rules.

## 4. Approve the Outline, Keep File Actions Separate

[Creative approvals](.agents/skills/tubecraft/references/scope-and-authority.md#user-control) owns the decision policy. With Outline only, a full-video request needs one routine creative checkpoint:

| Stage | What happens | Your action |
| --- | --- | --- |
| Direction + outline | Agent selects direction/title/hook and presents viewer, promise, payoff, emotional beats, and budgets | “I approve this outline. Draft the script within the agreed word budget.” |
| Draft + review | Agent drafts, runs Greenlight, makes one authorized local repair round, then rechecks the actual changes | No routine repair-selection prompt; material changes or missing essentials return to you |
| Delivery | Agent reports the exact candidate, final narration count, verdict, and remaining gaps | Optionally authorize a destination, e.g. “Save this passed candidate to drafts/midnight-stories/video-001.md. Do not overwrite an existing file.” |
| Rotation | Agent proposes the entry outside narration | Approve before appending it |

`Manual choices` restores unranked creative alternatives and approval for each repair pass. A review-only request reports findings without editing; an outline/research-only request does not expand into a full video merely because its outline was approved. Agent choices and repairs do not earn E1's human-review point.

Creative delegation never grants file-write or publishing permission. The example save path above is not a per-video storage/versioning standard.

A complete draft receives Greenlight A–F. Its report belongs outside narration. For Fiction, factual-only checks are marked inapplicable where appropriate; story consistency and the applicable craft checks still run.

Read the verdict literally:

- **PASS:** supported on the named current candidate, with applicable repairs rechecked.
- **FIX-THEN-PASS:** a repair work order, not a pass already earned.
- **FIX NEEDED:** an issue remains after the repair/check step.
- **HOLD:** the premise, evidence, structure, or originality needs more than local polishing.
- **PARTIAL REVIEW:** required evidence or a check was unavailable; not an unqualified pass.

A scanner result alone cannot earn PASS. A script pass does not certify a finished render or guarantee monetization.

## 5. Package the Passed Script

Once the exact candidate has passed:

```text
Package the passed candidate [file or revision] for midnight-stories using TubeCraft.

Reuse the selected working title if it still fits the passed script.
Otherwise follow my Creative approvals policy for title selection.
Include the description, tags, pinned comment, and two thumbnail prompts.
Show the proposed rotation entry last.
Use only supplied real channel links and destinations.
Do not publish, save, or update logs yet.
```

The default kit includes one selected display title, its count/rationale, and an underscored filename suggestion. To inspect alternatives instead, ask for three unranked titles; with Manual choices, select a title before the kit is completed. File writes and log updates still need separate approval. A title-only request can be provisional before a full script passes; a complete upload-ready kit uses the exact passed candidate. Social repurposing is optional and must be requested.

No named CTA destination means no stock spoken subscribe request. Supplying a destination permits relevant copy, not publishing or sending anything.

## 6. Request a Small Task Without Running Everything

Use a narrow request when you need a narrow change:

| Need | Copyable request |
| --- | --- |
| Hook only | “Use TubeCraft to propose three unranked hooks for this approved premise. Leave the body unchanged.” |
| Ending only | “Revise only the ending. Preserve the promised payoff, story canon or sourced meaning, and the join from the previous paragraph.” |
| Voice diagnosis | “Use tubecraft-voice to compare this passage with the channel's real anchor. Propose register changes without weakening its tension.” |
| Slop check | “Use tubecraft-humanizer on this candidate. Quote findings and proposed fixes before editing.” |
| Full review | “Use tubecraft-greenlight on this complete candidate. Report A–F, narration length, evidence, and checks not run.” |
| Research only | “Use tubecraft-research to build a factual brief on this topic. Stop at the brief; do not draft.” |
| Viewer/payoff | “Use tubecraft-brainstorm with this brief. Help me choose the viewer and Grand Payoff before outlining.” |
| Titles only | “Use tubecraft-packaging for three unranked working titles only. No full upload kit.” |
| Batch originality | “Use tubecraft-authenticity to compare these supplied scripts and references. Quote repeated patterns and propose actions; do not change uploads.” |

For Vidrush conversion, ask for the current candidate to be converted, with narration and production planning separated. Do not request a fresh story unless you want one.

For long-form work, request section control:

```text
Use TubeCraft to plan this long-form video before drafting.
Target: [total narration words]
Show section budgets and emotional beats. Wait for outline approval.
Then draft in order, one section at a time, carrying the full outline,
previous section's ending, source/story canon, and open loops forward.
Review the assembled complete candidate before calling it final.
```

## 7. Learn From Published Videos

After publication, typically 2–3 days later, supply the actual retention graph, view count, runtime, and matching script. For uncertain or low-view data, expect cautious conclusions rather than universal rules.

```text
Use tubecraft-retention-coaching for this midnight-stories video.

Video: [title or URL]
Published: [date]
Views: [current count]
Runtime: [duration]
Script: [matching file or text]
Retention graph: [attach screenshot or measurements]

Align the observed drops and recoveries with the script.
Separate observations from possible explanations.
Propose one dated lesson and a next-video test.
Wait for my approval before saving it.
```

Below about 500 views, conclusions are marked low confidence. Three or more consistent dated lessons can support a proposed channel rule, but only your approval promotes it. Keep the learning scoped to the relevant channel and format.

## 8. Recover When Something Is Missing

| Problem | What to ask |
| --- | --- |
| The agent does not recognize TubeCraft | “Read .agents/skills/tubecraft/SKILL.md directly, then open the relevant linked task skill.” |
| A reference link cannot be opened | Supply the actual transcript/source text; ask the agent to state what it could not read. |
| No real spoken anchor | Provide a real transcript in the publishing language before full drafting. |
| The draft sounds polished but unlike the channel | Ask for a voice-anchor comparison, not just fewer banned words. |
| A draft stops partway through | Resume from the approved outline and last completed section; do not silently call an incomplete script final. |
| You switch models or conversations | Ask for a handoff containing channel code, chosen direction/title/payoff, outline, sources or canon, voice anchor, current candidate, and unresolved findings. Verify those inputs in the new context. |
| The assistant claims readiness without review | Request Greenlight on the exact current candidate and ask which checks actually ran. |

For application/file/tool problems, use `tubecraft-setup-help`. File access and native discovery depend on the actual application; no particular command syntax is assumed here.

For the complete task list, see [README](README.md). For terminology, see [Glossary](GLOSSARY.md). The authoritative execution entrypoint is [TubeCraft](.agents/skills/tubecraft/SKILL.md).
