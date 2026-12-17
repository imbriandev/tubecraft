
# Channel Script Setup

## What this does

It builds the script profile for one YouTube channel: how the channel sounds, how its videos are shaped, who the viewer is, and two memory files every new script reads. When it is done, "write a script for <CODE>" works without re-explaining the channel.

It does not touch the YouTube account. Creating channels, verification, monetization settings and uploads are outside TubeCraft.

Tell the user in your first message, in your own words: this sets up how TubeCraft writes for your channel, it does not change your YouTube account, it takes about 15-25 minutes, and you will ask at most 6 questions.

## Rules

1. **At most 6 questions,** one per message, with options where possible. Everything else is inferred from the references and shown as a yes or no. A yes/no confirm is not a question.
2. **Ask before writing.** Show the file list and get an OK before creating anything. Ask again before overwriting. Never edit the method files in `.agents/skills/` during channel setup.
3. **No invented material.** No invented transcripts, audience data, view counts or quotes. If a step could not run, say so and why.
4. **Works without extra tools.** If a YouTube transcript tool is connected, use it. If not, ask for pasted transcripts.
5. **TubeCraft rules win by default.** Where a reference breaks a TubeCraft rule, show both and let the user choose. Log the choice with the date.
6. **Learn the shape, copy nothing.** References teach sound and structure. No hook, line, angle, title or topic from a reference goes into a script.

If the user already has a filled `CHANNEL-PROFILE.md` from v5.2, offer to carry its answers over and ask only what it leaves out.

## Step 1. The six questions

Skip any the user already answered.

1. **Channel name, and a readable channel code (slug).** Suggest a slug such as `midnight-stories` or `calm-woodshop` if they leave it blank. It names the folder: `channels/<CODE>/`. Follow the channel-code rules below; keep an existing short code unchanged.
2. **Who speaks on screen?** An unseen narrator (classic faceless), or a host the viewer sees: an AI avatar, you on camera, or a mix. A host means **host mode** (below). If the niche is money, health, law or politics and the host is an AI avatar, say once, before going on: the host can analyse and give a labelled opinion, but never advice or instructions (see the policy lines in `../../tubecraft/references/host-persona.md`).
3. **Publishing language.**
4. **Output mode:** Traditional (cues for an editor), or Vidrush or an avatar tool (clean narration only). For Vidrush, also note which model (Deep Video V2, v1 Pro, Mini or Persona I), because each takes a different script length.
5. **Typical video length.** Offer the rows of the Word Count table in `../../tubecraft/references/length.md` (STEP 7), or the Talking Point Density table for Vidrush. Store it as a word range.
6. **References:** 2-3 channels, or 3-5 video links, or 3-5 pasted transcripts. Tell the user: one style only (a mixed channel can give one on-camera and one voiceover reference in the same register), videos that clearly did well for their channel, in the publishing language (never a translated transcript), and narration that sounds like a person talking. In host mode, AI avatar videos are fine references.

### Channel codes and paths

- **New codes:** use a lowercase kebab-case slug, 1–63 ASCII characters, matching `^[a-z0-9]+(-[a-z0-9]+)*$`. Letters and digits may be separated by single hyphens; no spaces, dots, slashes, underscores, leading/trailing hyphens, or repeated hyphens. The channel's display name is separate and may contain spaces or non-ASCII text.
- **Existing short codes:** 2–4 ASCII letters such as `MNS`, `FIN`, or `hist` remain valid. Preserve their exact spelling and case in the profile, folder, prompts, and combined fallback filename. Never lowercase, rename, or migrate an existing channel automatically; a rename requires a separate explicit request and approval.
- **Validate before file access:** treat `<CODE>` as one folder/filename component, never as a path. If a supplied code fits neither rule, propose a valid slug and obtain confirmation before using it; do not silently normalize it. Keep resolved channel paths inside the user's project-root `channels/` directory, including when symlinks are present. Check for existing folders and case-only collisions before creating files; stop and ask rather than merge channels or overwrite data.
- Use the same approved code everywhere: `channels/calm-woodshop/`, `CHANNEL-calm-woodshop.md`, and "Write a script for calm-woodshop: [topic]." An externally supplied code uses these same rules and does not need to be shortened.

## Step 2. Get the transcripts

With a YouTube tool: for each reference channel, take its median views over the last 10-15 long-form uploads (skip Shorts and anything under a week old), then pick the 1-2 on-niche uploads that beat that median by the most. Show the picks with views and the channel's median. The user can swap any. Pull the full transcripts.

Without a tool, the transcripts come from question 6.

You need at least 2 full transcripts. With fewer, stop and say what is missing. Never build a profile from titles, summaries or memory. Report which videos you actually read.

## Step 3. Voice pass (sound only)

Use `../../tubecraft-voice/references/voice-anchoring.md`.

→ **Voice anchor:** copy a raw 60-90 second stretch (about 150-220 words) word for word from the body of the reference that beat its channel's median by the most, in the channel's main format, not the cold open. Leave it messy. Note the title, link and timestamps. If the user picks a stretch outside the main format (a story scene on a Take channel), say so and let them choose: pick a stretch in the main format, or change the main format.
→ **Common ground:** how long the sentences run, how the narrator moves between points, how numbers are spoken, how often the viewer is addressed, and whether the narrator says "I".
→ **Shapes to keep and shapes to avoid:** a few sentence patterns that show up, each quoted once, and a few that never do.

Show a short summary. The user confirms or corrects it.

## Step 4. Structure pass (shape only)

Use `../../tubecraft/references/structures.md` and `../../tubecraft/references/retention-mechanics.md`.

→ **The opening, as moves:** what the first half minute does, step by step. Never the hook's words.
→ **The body:** section order and rough share of runtime, how often a new question opens, how long each main point runs.
→ **Shared patterns only.** Keep what at least two references do. One-off quirks go on a "do not copy" list.
→ **Scale to the user's length.** Keep the shares, convert them to the user's word range.
→ **Clashes with TubeCraft:** a greeting before any tension, a long recap before the ending, a "like and subscribe" block. Show what the references do and what TubeCraft does, and ask yes or no. Log each answer with the date.
→ **First line of the template:** "Use this file for shape and timing. Every hook, angle, topic and sentence is written fresh."

## Step 5. Proposals to confirm

One yes or no each: the niche in one sentence, the viewer in one sentence (a working assumption unless the user has audience evidence), tone in 2-3 words, the user's own voice rules if they have any (saved word for word as Approved rules in the profile, so every script follows them), and the main format (Documentary, Listicle, Exposé, True Crime, Video Essay, Explainer, Comparison, or Take). Who is on screen comes from question 2 and works with any format. If the references pick a side on a debated question and prove it with numbers or footage, propose Take (Structure 8). If the user wants no preset structure on a Take channel, keep Take as the main format and make the spine (question, suspects, ladder, test case, story) the per-video choice. Never set the format to none.

Include **Creative approvals** in the proposed profile, using [user control](../../tubecraft/references/scope-and-authority.md#user-control). Confirm it with the profile, not as an extra intake question. Store the output mode and, for Vidrush, the chosen model so each video can inherit them. Existing profiles keep their explicit approval requirements; missing fields use the method defaults without silently rewriting the files.

## Step 6. Write the folder

Show this list, then wait for an OK:

```
channels/<CODE>/
  CHANNEL-PROFILE.md     the channel profile template, filled in
  STRUCTURE-TEMPLATE.md  from Step 4, with the user's choices
  ROTATION-LOG.md        title line and the log format from ../../tubecraft/references/rotation.md, no entries yet
  RETENTION-LESSONS.md   two headings, "Approved rules" and "Dated lessons", each "none yet"
```

`CHANNEL-PROFILE.md` follows `../assets/channel-profile-template.md`. Fields nobody answered (an avoid list, a CTA destination, trusted sources) stay "unknown". Do not ask extra questions to fill them.

If the app cannot write files (a Claude or ChatGPT upload project), say nothing was saved and print one combined file, `CHANNEL-<CODE>.md`, with the four files as its four sections, for the user to upload.

## Step 7. Hand-off

One short paragraph:

→ How to start: "Write a script for <CODE>: [topic]."
→ The retention loop below, in two sentences.
→ Until the user names a CTA destination (a link or a real video to point to), scripts have no spoken call to action and end at the payoff.

Then list the questions asked, the transcripts read, anything that did not run, and the files written.

## Host mode

For channels where the viewer sees the host: an AI avatar, the creator on camera, or a mix. Follow `../../tubecraft/references/host-persona.md` for the writing. During setup:

1. **References.** AI avatar videos are valid. Judge each by its transcript: does the host sound like a person talking to one viewer? Leave out any that read like an article.
2. **Host persona card.** In Step 5, draft the card from the references and the niche, ask for the host's name with it, and show it for a yes or edits. An AI host gets no credentials, results or expertise it does not have, even if the user asks. Explain why and offer the honest version.
3. **Opening beats.** Record how the reference hosts introduce themselves: how far in, and what comes first. If the references have no host, build the intro from the persona card and say so.

Add the "Platform risk, stated plainly" section of `../../tubecraft/references/host-persona.md` to the hand-off, once.

## The memory loop

**Before every script for this channel:** read `CHANNEL-PROFILE.md`, `STRUCTURE-TEMPLATE.md`, `ROTATION-LOG.md` and `RETENTION-LESSONS.md` (or the sections of `CHANNEL-<CODE>.md`). Approved rules must be followed. Dated lessons are suggestions. In an upload project, print updated sections for the user to replace.

**After the script is final:** ask before adding the rotation entry to `ROTATION-LOG.md` (format in `../../tubecraft/references/rotation.md`).

**Retention check:** 2-3 days after a video goes live, the user shares the retention graph and says "retention check: <title>". Use `../../tubecraft-retention-coaching/references/retention-coaching.md` to line it up with the script, then propose one dated lesson for `RETENTION-LESSONS.md`. Mark it low confidence under about 500 views. Ask before saving.

**From lesson to rule:** when 3 or more dated lessons point the same way, propose it as an approved rule. Nothing moves until the user says yes.

The user's own instructions beat these files.

## Updates

Everything this setup writes lives in `channels/`. A TubeCraft method update replaces the TubeCraft skill directories, never `channels/` or unrelated project files. Keep the `channels/` folder when moving to a new version.

---

**TubeCraft** · Channel Script Setup · inspired by something a TubeCraft user built


---
