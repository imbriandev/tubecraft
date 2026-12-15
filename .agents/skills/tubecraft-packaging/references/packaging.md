
# Packaging

A script that clears the greenlight audit is a finished script, and a finished script is still not an upload. You still need a title, a description, tags, a pinned comment, and a thumbnail direction, and the usual failure is writing those cold: the script gets the full pipeline and the metadata gets thirty seconds of generic default voice. A viewer meets the metadata first. This file turns the final script into the complete upload kit, in the channel's register, with every claim traced to what the script actually says and nothing invented on top.

It runs on three inputs that already exist by this point in the workflow:

→ The exact final script, with its review notes kept separately. Package a script whose Greenlight review is done; a source check alone is not a complete greenlight.
→ The brief from `../../tubecraft-research/references/research.md`, specifically its TOPIC and ANGLE fields.
→ The anchor sample from `../../tubecraft-voice/references/voice-anchoring.md`, the same one the script was written against.

This step is optional. Skipping it changes nothing upstream. It produces copy for upload fields, not a published video. Never upload, post, or change account settings without the user's explicit request. If a required source or script review is incomplete, the kit is provisional and must say so outside its copy boxes.

---

## The upload kit

The output is a sequence of labeled copy-paste boxes, one fenced code block per deliverable, in this order:

1. **TITLE**: the selected display title in one box, with framework, open question, character count, and rationale outside it. Under [creative approvals](../../tubecraft/references/scope-and-authority.md#user-control), a new selection under Manual choices or an explicit options request instead receives **TITLE OPTIONS**, each in its own box; wait for the choice before completing a full kit. An already selected, fitting title needs no new selection round
2. **TITLE (UNDERSCORED)**: one box, derived after selection
3. **DESCRIPTION**: one box
4. **TAGS**: one box
5. **PINNED COMMENT**: one box
6. **THUMBNAIL PROMPT A** and **THUMBNAIL PROMPT B**: one box each
7. **ROTATION LOG**: one box, always last

**The box rule:** anything meant to be pasted into a platform field lives inside its own fenced code block, so shipping each field is a single click on the copy button, never a select-and-drag. Commentary (framework names, the open question, the thumbnail critique) sits BETWEEN boxes, never inside them, because everything inside a box lands verbatim in the upload form.

How each field gets built:

### TITLE / TITLE OPTIONS

Read [title formulas](../../tubecraft/references/title-formulas.md) before generating titles. Its Working and final titles section owns candidate generation, the preferred length and exceptions, selection, and reuse of a fitting working title. That file carries editorial formula examples; its engagement scores have no recorded source. Use the patterns without presenting them as verified performance evidence.

→ **Start from the script's format.** Match content type to framework family using that file's tables and niche sections: a downfall story reaches for the Rise and Fall family ("The Rise and Fall of X"), a business exposé reaches for the Industry Exposés section ("What [Authority Figures] DON'T Tell You About X" or "Why is EVERYONE Leaving X? (WHAT'S REALLY GOING ON?)"), a documentary can reach for the Top 10 table's top scorer, "X REGRETS: Top 5 regrets from [Experienced Group]", when the material genuinely fits it. The Quick Reference table at the bottom gives the fastest format-to-framework map.
→ **Fill the X and Y slots from the script.** The names, the numbers, the specific entities the script actually covers. "How He Lost $47 Million" beats "How He Lost Money" only when the $47 million is in the script with its source.
→ **Report the actual title count and any length exception** outside the copy box, following the title library. Keep candidate frameworks in working notes when only the selected title is delivered.
→ **Check the pair, not just the title.** Title and thumbnail complement each other, they never repeat each other. Decide here what the title carries so the THUMBNAIL PROMPTS field can carry the other half.

### TITLE (UNDERSCORED)

The selected title, spaces replaced with underscores, punctuation that breaks filenames stripped (slashes, colons, question marks, quotes). This is a filename suggestion, not a display title, permission to save, or a per-video folder/storage convention.

### DESCRIPTION

Two or three short paragraphs, written like the channel talks:

→ **Paragraph 1 restates the hook's tension** in fresh words. Same jolt, same open loop, new sentence, so a reader who lands on the description gets pulled in the same way a viewer does at second five. Never paste the hook verbatim. The first line does the work: YouTube truncates everything past roughly the first 125-150 characters behind "more," so the strongest hook-restate goes first deliberately.
→ **Paragraph 2 (and 3 if needed) states what the video covers,** in the order the script covers it, with the TOPIC's searchable words worked in where they fit naturally. The brief's TOPIC field was written in words a viewer would actually search; those words belong here, in sentences, never as a keyword pile.
→ **Zero slop, zero hype.** No "you won't believe," no adjective stacking, no promise the script does not pay off. The description is spoken copy in disguise: run it against the anchor sample like any other paragraph you would read into a microphone.
→ **One relevant channel link, when supplied or verified.** Follow the channel's description convention and use its real destination. If the handle or CTA destination is missing, ask or omit the link with a note outside the copy box. Never ship `@handle`, an invented URL, or a claimed link test that did not happen.

### TAGS

15 to 25, comma-separated, all traceable to the script, its brief, or its niche and format:

→ The subjects by name: people, companies, places, events the script actually covers.
→ The TOPIC's search phrasings and close variants a viewer would type.
→ The niche's standing terms and the format term (documentary, explainer, true crime) when they apply.
→ Nothing trend-jacked. A tag for something the video never mentions is an invented claim in tag form, and it teaches the algorithm to show the video to viewers who will click away.
→ **The full comma-separated string fits YouTube's 500-character tag field.** Count it before shipping the box. Over the cap: cut whole tags, weakest first, never truncate one mid-word. State the character count under the box (outside it) so pasting is a known-safe click.

### PINNED COMMENT

One comment, in the channel's voice, that extends the video instead of closing it. The pinned comment lands inside the same Action Window that `../../tubecraft/references/ending.md` builds the outro around, so the same psychology governs it:

→ **One move only.** A detail that got cut for time, a sharper version of one claim, or a direct question that drives replies. Never a stack of asks, per that file's Decision Fatigue rule.
→ **A cut detail needs a source, and this is a rule, not a preference.** The detail is usable only when it sits in the brief's PROOF BANK with its source on the line. No PROOF BANK entry means no cut-detail comment: use the question that drives replies instead. A pinned comment is a public factual claim under the channel's name, and the verify-or-cut rule keeps applying when the sentence lives below the video instead of in it.
→ **Never "thanks for watching."** That is the Gratitude Trap: closure ends the interaction, and a closed viewer scrolls on. Keep the loop open.
→ **A question beats a statement** when the script left a genuine fork: "the part I could not fit: [detail from the research that traces to the PROOF BANK]. Would you have made the same call?" reads like the channel and feeds the comment section the algorithm reads.
→ If the outro already drives one CTA, the pinned comment does not repeat it. Two surfaces, two different moves.

### THUMBNAIL PROMPTS (A and B)

Two prompts, one box each, and Prompt A changes shape depending on what the user brought:

→ **An existing thumbnail is attached** (a Vidrush render, a designer draft, a rough mockup): **Prompt A becomes a correction pass.** First, outside the box, a two-line critique: one line on what the existing thumbnail does right, one on what fails (readability at small size, dead space, overlay competing with the title, subject too small). Then the box holds an image-EDIT prompt that fixes only the named failures and keeps everything that works. Never a from-scratch prompt when a correctable thumbnail exists; the user already paid for that render.
→ **No thumbnail attached: Prompt A prompts fresh in the channel's existing style.** Name the style concretely from real uploads (color treatment, framing, whether faces or objects dominate) so the result sits next to the back catalog without a seam. No uploads yet? Anchor to the niche, the same move `../../tubecraft-voice/references/voice-anchoring.md` makes for the spoken sample: name a top performer in your lane and prompt in that channel's style, stated as such ("in the style of [niche leader]'s thumbnails: ..."). Never invent an "existing style" for a channel that has none.
→ **Prompt B is always the fresh take** on the same video: different composition or emotional angle, still honest to the content. This is the A/B candidate, not a replacement for the house look (or the corrected render) in Prompt A.
→ **Every prompt specifies composition, subject, and a text overlay of 3 words maximum.** The overlay never repeats the title: the title carries the text hook, the thumbnail carries the visual hook, per the complement rule in `../../tubecraft/references/title-formulas.md`. If the title asks the question, the overlay shows the stakes, and the reverse.
→ Both prompts depict only what the video contains. A thumbnail promising a scene the script never delivers is the visual version of a bait-and-switch title.

### ROTATION LOG (always the last box)

The handoff that keeps the next script from repeating this one. `../../tubecraft/references/rotation.md` tracks which slot selections this script consumed; a new chat starts blind to that log unless it travels. The kit's final box carries the current rotation log state, in that file's own log format, so starting the next script is one paste:

→ Copy the log AS THE ROTATION FILE DEFINES IT, current through this script: every slot, what this script used, what is now due next. No summarizing, no "see previous chat."
→ Under the box (outside it), one line of instruction in plain words: "paste this at the top of your next script chat so rotation continues from here."
→ A kit with no rotation log is incomplete even though the upload itself never uses it; the log is what makes script N+1 sound different from script N, and losing it between chats is how channels drift back into repetition.

---

## Rules

The discipline layer. Every field above passes all five before the kit ships:

→ **Everything in the CHANNEL's voice.** The description and the pinned comment are spoken copy: run them against the anchor sample with the same shape test `../../tubecraft-voice/references/voice-anchoring.md` applies to the script, sentence by sentence. A handwritten script sitting under a generic default-voice description reads as two different authors, and the metadata is the one the viewer meets first. That mismatch burns the credibility the script just earned.
→ **Anchor the written surface too.** The spoken transcript carries no casing, punctuation, or emoji signal, so a lowercase-casual channel can get a standard-register kit that still passes the shape test. When the channel has uploads, pull 1-2 real published descriptions and pinned comments as the written-surface anchor and match their casing, punctuation, and emoji density. No uploads yet, inherit those surface conventions from the niche anchor's channel.
→ **Nothing invented.** Every claim in the description, every tag, every pinned comment, every overlay traces to the script or to a verified PROOF BANK item from the brief. No stat, name, or promise appears in the kit that does not appear in one of those two places. The verify-or-cut rule from `../../tubecraft-research/references/research.md` applies to metadata exactly as it applies to the script: if it did not survive sourcing, it does not get resurrected in a description because the metadata "needed a number there."
→ **Title options clear the same bar as hooks.** Specific, tension-forward, zero clickbait the video cannot cash. The greenlight audit's A5 check already built a promise map from hook to body; the chosen title must map onto a payoff inside that same map. A title promising "five signs" over a script that delivers three is a bait-and-switch at the packaging layer, and it fails here for the same reason it would have failed there.
→ **No banned slop vocabulary anywhere in the kit.** The machine-ban list in `../../tubecraft-humanizer/references/humanizer.md` (Two-tier bans, machine tier) applies to titles, descriptions, tags, comments, and overlays with zero adjudication, the same as it applies to spoken copy. A banned phrase in a description is still shipped slop.

Before the kit ships, run this sweep against the filled block, top to bottom:

→ Every number in the kit traces to the script or to a verified PROOF BANK item from the brief, with the same value. A rounded or "improved" number in the title is a new unsourced number.
→ Every name in the kit is spelled the way the script spells it. Titles and tags are where misspellings go public.
→ The selected title or requested options follow the candidate/reuse rules in `../../tubecraft/references/title-formulas.md`, with frameworks, counts, and any exceptions accounted for.
→ The description and pinned comment pass the shape test against the anchor sample, sentence by sentence, with no sentence waved through because it is "just metadata."
→ The tag list holds between 15 and 25 entries, the full string fits YouTube's 500-character tag field, and cutting any tag would remove a real subject rather than filler.
→ The two thumbnail prompts each carry all three parts: composition, subject, and an overlay of 3 words or fewer, and Prompt A is a correction pass whenever an existing thumbnail was attached.
→ Every paste-destined deliverable sits in its own fenced box with zero commentary inside it, and the ROTATION LOG box is present and current through this script.

Run one complete check of the actual kit. Repair the findings, then reread the changed fields and their title-to-body promise. Do not repeat unrelated checks indefinitely. Keep any unresolved issue outside the paste-ready copy and label the kit provisional.

---

## Social tier (on request)

Only when the user asks for it, never by default. Short repurpose posts for any platforms the user names: X, Facebook, Instagram, Pinterest, Medium, wherever the channel distributes.

→ Each post is a native rewrite of the video's single strongest insight, the one claim or reveal the script most earns. Written to stand alone on that platform, in the channel's voice.
→ Never a link-dump announcement ("new video is up, link below"). The post delivers the insight; the video link rides along as the place to go deeper.
→ Each post ships in its own copy-paste box and respects its platform's hard cap: Pinterest descriptions 800 characters, X 280 unless the account has long posts, and whatever cap the user's other named platforms enforce. Verify the count before the box ships, same as the tag field.
→ All five Rules above apply unchanged: channel voice on both surfaces, nothing invented, no slop, every claim traced to the script or the PROOF BANK.

This tier is an extension, not the core. The upload kit is complete without it.

---

## How to run it

After the greenlight audit returns PASS, say **"package it"**, or let the master workflow's packaging step invoke this file directly. Inputs: the final stripped script + the brief's TOPIC and ANGLE + the anchor sample. Output: the upload kit block, filled in, nothing else.

---

**TubeCraft** - The script is not done until it is uploadable.


---
