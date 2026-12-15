## VIDRUSH MODE: Additional Requirements

**Only applies when Output Mode = Vidrush AI**

These are TubeCraft production conventions. Vendor features, controls, pricing, and render behavior can change; confirm them in the tool before a batch. Keep the Four Pillars production brief separate from the narration field, which contains only words intended to be spoken.

### The Four Pillars Production Brief

Prepare this structure outside the clean narration. Use it only in the current tool's appropriate planning fields:

```
🎥 What the Video Is About
[2-3 sentences: core thesis, central conflict, what viewers will learn]

🗣️ Style of Talking
[Tone description: conversational expert, investigative documentary, etc.]
[Emotional arc: building tension, mounting evidence, satisfying reveals]

🎯 Who This Video Is For
[Audience description + 2-3 example YouTube titles they'd click]

📌 Key Facts Covered
1. [Main point with visual keywords]
   - Supporting detail
   - Another detail
2. [Next main point]
   - Details...
[Continue for all sections]
```

### Talking Point Density

Match content density to video length:

| Video Length | Main Points | Words at 150 a minute |
|--------------|-------------|-------|
| 6-8 min | 4-5 | 900-1,200 |
| 10-12 min | 7-8 | 1,500-1,800 |
| 18-20 min | 12-15 | 2,700-3,000 |
| 30-40 min | 20-30 | 4,500-6,000 |

Words = minutes × the voice's pace. Vidrush measures narration time, and its voices run at different speeds, so 150 a minute is a starting point. Time one short render, store the real pace in the channel profile, and use it from then on.

The top row does not fit Deep Video V2 (10 to 30 minutes), and the bottom row fits only v1 Pro, Mini and Persona I (up to 40 minutes).

**Listicles:** Vidrush allows about 1.3 list items per minute. A 10-12 minute video takes 4 to 16 items, an 18-20 minute video 6 to 26. More than that and each item gets a few seconds.

**Sign-off:** TubeCraft ends at the payoff, with no stock subscribe line. Vidrush adds its Subscribe overlay or What's Next animation only when the script ends on a spoken sign-off. If the user wants that overlay, they say so, and you add one short sign-off line after the payoff.

Never add repetition to meet a length.

**Too few points:** AI pads with repetition
**Too many points:** Content feels rushed

### Listicle Number Format (Vidrush)

Write numbers as words for natural TTS:

✅ "Number eight. The diagnostic fee shakedown."
❌ "Number 8: The diagnostic fee shakedown"
❌ "#8 - The diagnostic fee"

### In-Body Numbers (Vidrush): years, money, stats

The words-not-digits rule above applies to LISTICLE and CHAPTER markers only, because the spoken "Number eight" IS the chapter announcement. It does not extend to the body. In-body numbers stay as digits, the way every example script in this system writes them ("45 years," "800 stores," "discovered radium in 1898"):

✅ "In 1976, the company opened 800 stores and made $2.3 billion."
❌ "In nineteen seventy-six, the company opened eight hundred stores..."

Why: modern TTS reads years, dollar amounts, and stats correctly from digits, spelled-out prose bloats the word count against the Talking Point Density targets, and a digits body stays readable for anyone editing the script. Keep commas in large numbers ("1,200," not "1200"); they steer the TTS grouping.

One escape hatch: if your first render misreads a SPECIFIC number (a decimal, a model number, an unusual currency), spell that one instance the way it should be spoken and leave the rest as digits. Same verify-against-your-render rule as the chapter markers above. This moves.

Vidrush's numbered-chapter title animation has changed behavior over time, and [Number X] style markers may no longer trigger it. Do not rely on a marker to announce the chapter. State the number IN the narration itself so the chapter lands in audio regardless:

✅ "Number seven. The warranty clause nobody reads."
❌ A [Number 7] marker with narration that never says "number seven"

Verify against your first render whether Vidrush's current syntax needs anything extra on top of the spoken number. Check their current docs before a big batch. This moves.

### Introduce Each Person ONCE (Vidrush)

Vidrush fires its character-introduction animation every time a name appears in an introductory frame (any "a [role] named [Full Name]"-style framing, or a full-name first-mention repeated later in the script), and it frequently mangles the render. Introduce each person by full name ONCE, at first mention. Every mention after that uses a pronoun, the surname alone, or a role descriptor ("the biologist," "she").

✅ First mention: "Marie Curie discovered radium in 1898." Later mentions: "Curie refused to patent it." / "the physicist"
❌ "A scientist named Marie Curie..." then later "a scientist named Marie Curie" again = two intro animations, two chances at a mangled render

### Mid-Roll CTA (55-65% through)

Only when the user has named a destination (a link or a real video). Write it out of the moment, in the channel's voice, never a stock line. No destination, no spoken ask.

```
[One line that points to the user's named destination, tied to what was just said.]

Now let's talk about [next section].
```

### Reference Video Technique (Advanced)

To teach Vidrush a specific narration style, include a YouTube URL of a video with narration you want to emulate:

```
🎥 What the Video Is About
[Your description]

🗣️ Style of Talking
Match the narration style of this video: [YouTube URL]
[Additional style notes if needed]

🎯 Who This Video Is For
[Your audience]

📌 Key Facts Covered
[Your outline]
```

Vidrush analyzes the reference video's pacing, tone, and delivery, then applies similar patterns to your script. Works best with human-narrated videos (not AI voices).

### Vidrush capabilities to verify in your current version

The following restrictions and vendor behaviors are retained as production cautions from earlier TubeCraft editions, not a freshly tested specification. Check the current tool and a short render before relying on them. Do not infer copyright permission from footage being available online.

**What v1 Pro, Mini and Persona I can't produce** (Deep Video V2 handles tutorials, animation, diagrams and 3D; see the model table in Mode B):
- ❌ Compilations ("Funniest TikTok Fails") - cannot aggregate clips with original audio
- ❌ Reaction/Commentary - no picture-in-picture capability
- ❌ Software tutorials - no screen recording
- ❌ Vlog-style content - system creates narration-over-B-roll only
- ❌ Gaming content - cannot capture gameplay footage
- ❌ Custom 3D animation or complex motion graphics
- ❌ Green screen compositing
- ❌ Diagrams or labeled infographics from scratch

**Content that struggles:**
- ⚠️ Hyper-local events without documentation (the small-town murder with three photos)
- ⚠️ Pre-camera historical events (medieval battles = same five paintings on repeat)
- ⚠️ Private or unfilmed events
- ⚠️ Niche fiction without mainstream coverage
- ⚠️ Topics requiring original audio clips (Vidrush cannot use actual speeches)

### B-Roll Availability Test (Ask Before EVERY Video)

1. Is there **20+ minutes** of footage available online for this topic?
2. Is the footage **copyright-free or fair use**?
3. Can you find fresh footage for **50+ videos** in this niche?
4. Does the footage **match viewer expectations**?

**If ANY answer is "no"** → The topic will struggle on Vidrush.

### Listicle Item Counts (Vidrush)

| Video Length | Item Count |
|--------------|------------|
| 6-8 min | 3-8 items |
| 10-12 min | 5-10 items |
| 18-20 min | 7-20 items |
| 30-40 min | 15-40 items |

### Hierarchical Structure Requirement

Vidrush requires strict hierarchical formatting in Key Facts:

```
1. First Main Point
   - Supporting detail with visual keywords
   - Another supporting detail
   - Sub-detail if needed

2. Second Main Point
   - Supporting detail
   - Another detail
```

**"Fake Depth" Warning:** Multiple bullets that rephrase the same idea trigger internal validation warnings. Each bullet must add NEW information.

### Voice Selection Tips

- ✅ Use standard, conversational voices
- ❌ Avoid "upbeat" or "special" voices (glitch more during long generations)
- ❌ Avoid known unstable voices like "Broadcast News Brian"
- 💡 Slightly imperfect "bedroom recorder" voices often build more trust than polished corporate announcers

### VidRush Word Count Rule

When calculating word count for VidRush custom script mode, count ONLY the TTS-ready prose. Exclude the Four Pillars header section (Director's Brief, Style Guide, Target Audience, Key Facts outline). A "2,000 word script" means 2,000 words of narration, not 2,000 words total including the header.

### Custom VO vs Script-Only Workflow

Two VidRush workflows exist:

1. **Custom VO:** Write the script, record your narration, and use the current tool's supported audio workflow. This gives you control over delivery; it does not establish monetization eligibility.

2. **Script-only:** Paste the clean narration into the supported custom-script field and inspect the generated delivery. Check current pricing and feature availability; this guide makes no credit-cost claim.

Choose by creative control and the actual result. Neither route guarantees a policy outcome.

### VidRush Visual Models

Which model renders what, with lengths and avatar support: see the model table in Mode B above.

---

