## OUTPUT MODE (Specify Before Writing)

**Resolve the output target from the request, then the approved channel profile. Default to Traditional only when neither specifies a mode.**

### Mode A: Traditional Editing (Default)
Use when editing manually or handing off to a video editor.

**Output includes:**
- `[VISUAL:]`, `[B-ROLL:]`, `[CLIP:]` notation
- Timestamps for structure guidance
- Stage directions where helpful

### Mode B: Vidrush AI
Use when outputting to Vidrush for AI video generation.

**Output includes:**
- Clean TTS-ready prose ONLY (Vidrush reads everything aloud)
- A separate Four Pillars production brief (never inside the narration field)
- Visual keywords embedded naturally in sentences

**Vidrush hard rules:**
- ❌ NEVER: `[B-ROLL: city skyline]` → TTS reads brackets aloud
- ✅ INSTEAD: "the Manhattan skyline at dusk" → Footage Agent finds visuals
- ❌ NEVER: Timestamps `(0:00-1:30)`
- ❌ NEVER: Stage directions `[PAUSE]`, `[MUSIC SWELLS]`
- ❌ NEVER: Speaker labels `NARRATOR:`
- ❌ NEVER: URLs (TTS reads "h-t-t-p-colon-slash-slash")
- ❌ NEVER: a word written in all capitals for emphasis → the voice spells it out letter by letter. Put the emphasis in the wording. Same for names: an acronym said letter by letter (NFL, NBA) can stay in capitals, but a name said as a word goes in normal case ("Attom", not "ATTOM"), and abbreviations are spelled out ("Street", not "St").
- ❌ NEVER: a line that points at the screen ("as you can see here", "look at this chart") → the narration can't control what is shown. Describe the thing instead.
- ❌ NEVER: the same passage twice → Vidrush rejects a script with a repeated block of 1,000 characters or more.
- ❌ NEVER: tab indentation → use plain line breaks.
- Write in English, German or Spanish. Vidrush rejects other languages.

**Triggering Vidrush mode** (any of these work):
- "Output Mode: Vidrush"
- "for Vidrush"
- "Vidrush mode"
- "Vidrush format"

Select Vidrush from an explicit request or the approved channel default. A request for "clean TTS prose" describes a narration-only deliverable for the current destination; it does not select Vidrush or import its restrictions. Keep the publishing language and channel defaults unless the user overrides them.

---

### Mode Conversion

**Converting Traditional → Vidrush:**
```
Convert this script to Vidrush format. Remove all visual cues and embed
keywords naturally in the prose.
```

**TTS Cleaning (for any script going to Vidrush):**
```
Clean this script for Text-to-Speech. Remove all non-narration text including
speaker labels, timestamps, stage directions, notes, and URLs.
```

**Converting Vidrush → Traditional:**
```
Convert this script to Traditional format. Add [B-ROLL:], [CLIP:], and
[TEXT ON SCREEN:] cues throughout.
```

---

### Vidrush Format Recommendations

**Best formats for Vidrush:**
- ✅ Listicles (numbered items work great)
- ✅ Documentaries (narrative flow)
- ✅ Exposés (investigation style)
- ✅ Explainers (educational content)

**Challenging for Vidrush:**
- ⚠️ True Crime (may need specific crime scene footage that's hard to match)
- ⚠️ Celebrity deep-dives (needs specific person footage)
- ⚠️ Breaking news (footage may not exist yet)

**Ask which Vidrush model the video is for.** The script has to fit it. Read from Vidrush's docs on November 17, 2026; they change, so check `docs.vidrush.ai` before a batch.

| Model | Script length | Avatar host | Good to know |
|---|---|---|---|
| Deep Video V2 (beta) | 10 to 30 minutes | No | Builds animation, maps, diagrams and 3D around the narration. Also takes tutorials, reviews and stories. |
| Deep Video v1 Pro | 6 to 60 minutes | Yes | Documentary, explainer, essay, news and top 10 only. |
| Deep Video v1 Mini | 6 to 60 minutes | No | Images only. Same five formats. |
| Persona I | 6 to 40 minutes | Always | An avatar host with every visual generated for the line. Needs your own script. |

→ A script outside the model's length is rejected. Length is counted in narration time, so a fast voice needs more words.
→ On v1 Pro, Mini and Persona I, a made-up story, a tutorial or a reaction-style script typed in as a Custom Script is rejected. Use V2 for those, or write it as a documentary or explainer.
→ V2 follows the narration closely. Name what should be on screen in the sentence itself ("the First National Bank in downtown Miami"), so it has something to build.
→ Avatar host: pick v1 Pro or Persona I, and read `host-persona.md`.
→ Persona I has no prompt box: the user pastes the narration only, so the Four Pillars brief is not used there.

**Before writing for Vidrush, verify:**
1. Is there enough stock footage for this topic?
2. Are there specific people/places that MUST be shown?
3. If footage is limited, can you write around it with more conceptual visuals?

**If footage is limited:** Focus on conceptual keywords (emotions, actions, objects) rather than specific people/locations. Write "a woman checking her phone in a coffee shop" instead of "Sarah checking her phone at Starbucks."

---

