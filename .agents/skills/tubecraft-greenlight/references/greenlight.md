
# Greenlight Audit

A complete draft receives one review across six groups, A through F. Begin with the actual narration, then check the source evidence and craft criteria.

**Who reviews.** The review runs in the same session, right after the draft. If authorized and the app can start a subagent (Claude Code, Codex, Cowork), hand it the final script, the brief (with every factual proof item's quoted source sentence or fiction's labeled story canon, the selected viewer and Grand Payoff, with outline-approval status), the channel's files and only what this review opens: this file, `../../tubecraft/references/scope-and-authority.md`, `../../tubecraft/references/fiction.md` for a fiction or mixed brief, `../../tubecraft-humanizer/references/humanizer.md`, `../../tubecraft-voice/references/voice-anchoring.md`, `../../tubecraft/references/retention-mechanics.md`, the two hook swipe files for A4, the ANTI-AI SLOP CHECKLIST in `../../tubecraft/references/anti-slop.md` for D6, `../../tubecraft/references/host-persona.md` on a host-led script, STRUCTURE 8 of `../../tubecraft/references/structures.md` on a Take script, and the applicable branch references in the Output-mode scan below. Not the rest of the master or the other skill files: they are for writing, and loading them doubles the usage. If it cannot, the same chat runs the review as its own step. Either way: one read of the whole script, a numbered list of fixes, then the writer applies repairs authorized by [creative approvals](../../tubecraft/references/scope-and-authority.md#user-control) and runs the fix-text read. A standalone review reports findings unless editing was authorized.

The rules for every complete-script review:

→ **Cover Groups A-F and the [output-mode scan](#output-mode-scan) on a complete script.** For a local revision, revisit the affected criteria. Mark an inapplicable criterion N/A with its reason; mark an inaccessible source or an unperformed comparison NOT RUN. Neither means clean.
→ **Collect every finding before rendering the verdict.** A HOLD in one group changes whether fixing the others matters, so grade the whole script first, decide second.
→ **A finding needs evidence.** Name what you checked against and quote what you found. "Checked, fine" is a rubber stamp; Group D makes the evidence rule explicit, and it binds A, B, and C in artifacts, not in spirit. On a clean result, A, B, and C each carry a cheap artifact in the verdict block, mandatory even when the group passes:
  → **A line:** quote sentence one verbatim, state the hook word count, and name the turn (But / However / equivalent).
  → **A5/C5 line:** name the promise the hook makes, and map each promised item to the exact body section that pays it off.
  → **B line:** the loop ledger, every opened loop and the line where it closes.
  A group that reports "clean" without its artifact is a rubber stamp and sends the audit back to that group, same logic as D4.
→ **A finding is held to the same evidence bar as a clean pass.** To fail any check, quote the exact offending text from the script AND name the pass-condition it violates. If you cannot quote a line that fails the stated condition, there is no finding, mark the check clean. A hook whose first sentence already contains the reversal or jolt passes A2 even if a later sentence is weaker; do not manufacture a failure the text does not support. This kills false positives without softening a single real catch: a genuinely bad hook still has quotable failing text, so the bar that stops the invented finding never blocks the true one.
→ **Facts.** If you can't point to where a fact came from, cut it or say it's disputed. Check each fact against the source sentence quoted in the notes. Paraphrase is fine; a changed meaning is not: a bigger number, the top of a range, or "about" and "alleged" gone. A fact in the script that isn't in the notes gets cut, unless the reviewer re-opens a source, quotes it and adds it to the notes. For the facts the hook and the title stand on, open the source again.
→ **Take script (Structure 8):** name the spine; every chapter answers a named objection; every number is followed by what it means; the other side's best case appears early at full strength; the verdict keeps what the other side got right and answers the hook. A chapter that answers no objection is a cut.
→ **Host-led script:** also run the five host checks in `../../tubecraft/references/host-persona.md` ("Review additions").
→ **Check repairs on the actual revised text.** One full review, one repair round, and one fix-text read are the default. A claim that a fix was made is not evidence that it worked. Recheck the changed passage, the surrounding paragraph, and both surviving sides of any deletion.
→ **Verify final narration length under `../../tubecraft/references/length.md` (STEP 7).** Measure narration only and recount after narration edits. Report the requested target/range, allowed bounds, measured count, and counting method outside the script. Default tolerance is ±10%, including outside a stated range; honor explicitly strict/exact limits or a different requested tolerance. A remaining miss is FIX NEEDED. If reliable counting is unavailable, mark length UNVERIFIED and the review PARTIAL rather than claiming PASS.

Read the narration from beginning to end before consulting the outline or previous verdict. Ignore headings, production cues, and notes during this first listen simulation. Record where a viewer would lose the subject, causal link, promised answer, or meaning. This is a text read unless actual audio was heard; never claim a recording was reviewed when it was not.

Then apply A-C for structure and promise, D for register and evidence, E for originality, and F for audience and craft. If a structural HOLD would invalidate the draft, identify it before polishing. After repairs, preserve necessary qualifiers, dates, numbers, and causal reasoning. Removing a hedge must not turn an uncertain finding into a certainty.

**First script on a new channel.** No upload history never blocks a PASS. The voice anchor is the reference transcript from Channel Script Setup (or a sample the user supplied). C3 is graded against the viewer in the channel profile, in the niche's own words (on a new channel that viewer is a working assumption, so say so). With an empty rotation log, original structure is judged against the most-viewed video on the topic that the research notes name. If the notes name none, that signal is NOT RUN, not a 0. A4 uses the swipe files.

Keep the review block outside narration. A good spoken read cannot verify an unopened source or certify a finished video.

---

## Group A - Hook

- [ ] **A1. First-50 discipline.** Pattern interrupt + specific proof + open loop, all landing inside the first ~50 seconds. The hook runs under 100 words and contains a "But" or "However" turn, or an equivalent turn (a reversal the words "but" or "however" would introduce, however it is actually phrased). Names and numbers are specific, never vague, and every number is real and sourced.
  **Pass:** all three elements present, under 100 words, turn present, zero unsourced numbers.

- [ ] **A2. Scroll-stop.** Sentence one is a jolt, not homework and not a greeting. No wind-up, no "in this video," no backstory before the tension.
  **Pass:** the first sentence, read alone, gives a viewer a reason to stay.

- [ ] **A3. Four-part shape.** The hook runs the four-part build: Context Lean (the one line of grounding the jolt needs), Scroll-Stop Interjection (the jolt itself), Contrarian Snapback (the turn against what the viewer expected), Promise (what the video will show). The parts can compress or overlap in a short hook; what fails is a hook missing the turn or the promise entirely.
  **Pass:** all four parts identifiable, in shapes a narrator can actually say (Group D applies to the hook hardest of all).

- [ ] **A4. The bar, not the batch.** The hook clears your niche's proven winners on its own merits, not just "differs from your last upload." Grade against 2-3 top-performing hooks in your lane, and those hooks come from a real source, never memory. Pull them verbatim from one of: the user, the session's research step, or the shipped swipe files (`../../tubecraft/references/hook-bank.md`, `../../tubecraft/references/niche-hooks.md`). Quote the ones you graded against in the A4 result. A remembered "winner" is the exact failure `../../tubecraft-voice/references/voice-anchoring.md` forbids for anchors: the model invents a plausible hook and grades against fiction. If none of the three sources gives you a real comparison hook, A4 is BLOCKED: could not run this check, no comparison source in the session. Record it as BLOCKED on the A verdict line, and stop there. BLOCKED is a not-run, not a defect: it is NOT counted among the numbered fixes and it is NOT a reason to withhold PASS on the other groups. A4 becomes an actual finding only when a comparison source WAS available and the hook lost against it, quoted per the evidence bar. In a real session the research step or the swipe files supply the comparison, so a BLOCKED A4 usually means that step has not run yet, never that the hook failed.
  → Is the video's best tension planted in the hook, instead of saved for the climax?
  → Does the proof or artifact land before any setup or backstory?
  → Would this stop the scroll sitting next to those winners?
  **Pass:** yes to all three, graded against quoted real hooks. A hook that fails any of them gets rewritten around the video's strongest move, then re-graded.

- [ ] **A5. Promise made, specific, and mapped.** One clear promise. It matches the title (the selected working title carried with the brief and outline), no bait-and-switch. Every item the hook promises ("three signs," "the full timeline") maps 1:1 to a real section in the body. After any hook rewrite, check for a leftover second enumeration, and check that Section 1 bridges from the hook instead of restating it verbatim.
  **Pass:** promise = title = body structure, verified against the actual body, not the outline.

- [ ] **A6. Hook claims hold up.** Any stat or claim in the hook is consistent with what the body actually shows. A hook that says "lost everything" over a body that shows "down for one quarter" is an over-promise and fails.
  **Pass:** no hook claim exceeds its body evidence.

## Group B - Retention

The terms below are defined in `../../tubecraft/references/retention-mechanics.md`. Use its definitions, never a paraphrase from memory.

- [ ] **B1. Dopamine Ladder ascent.** The script climbs the ladder: the hook triggers Captivation (an open question pops in the viewer's mind), each section builds Anticipation before its answer, Validation closes each loop completely with a non-obvious payoff, and the close points at a concrete next thing.
  **Pass:** every opened loop closes, and no loop closes without the next one opening (until the final payoff).

- [ ] **B2. But/Therefore chaining.** Beats connect causally. Test every join between beats: does it read as "but" or "therefore"? A join that only reads as "and then" is flat.

  **Fails because:**
  ```
  "The channel posted daily, and then it tried a new niche, and then the views went up."
  ```
  Three events, zero causality. Add the obstacle, the turn, or the consequence until each join reads as "but" or "therefore."
  **Pass:** zero "and then" joins across the script.

- [ ] **B3. Rehook cadence.** A transition or rehook lands at least every 60-90 seconds, using the Change Rate Benchmarks in `../../tubecraft/references/retention-mechanics.md`: rehook every 60-90 seconds, mini-payoff every 60-90 seconds, new information every 15-30 seconds. Preserve explicitly scoped niche/channel exceptions. Within 10 seconds of every payoff, the next curiosity gap is already open. Convert seconds to words at ~145-150 spoken words per minute (the same rate the workflow's length calibration uses), so 90 seconds is about 220 words; measure the flat stretch in words, not a stopwatch you do not have.
  **Pass:** no flat stretch longer than 90 seconds (~220 words), no payoff followed by silence.

- [ ] **B4. None of the 4 Deadly Retention Mistakes.**
  → **The Delay Disease:** the first 10 seconds state what the video is about, using "you" or "your" in formats that talk to the viewer. A proof-first hook can open on the number and bring the "you" in within about 15 seconds. A slow, throat-clearing open fails.
  → **The Context Dump:** the Golden Ratio holds: ~30 seconds of context for every ~60 seconds of action and examples. Show it working before explaining why it works. The post-hook bridge is where this one lives: the first sentence after the hook pays or escalates, never orients. An opener like "To understand why..." or "First, let's go back..." with no payoff beat before it is a finding; quote it.
  → **The Payoff Void:** after each payoff, the next loop opens within 10 seconds. The "I got what I came for" exit window never stays open.
  → **The Grand Payoff Betrayal:** the main payoff is foreshadowed three times (hook, then twice more spaced across the body, scaled to runtime, around minute 3 and minute 8 on a ten-minute video, proportionally earlier on a short one) and delivered as the culmination of everything before it, never swapped for something smaller.
  **Pass:** zero of the four present anywhere in the script.

- [ ] **B5. Progression.** Every paragraph delivers at least one of the 4 Elements of Progression: new information, progression toward the goal, regression or obstacles, or emotional change.
  **Pass:** no paragraph delivers none of the four.

- [ ] **B6. Sentence rhythm.** Lengths vary, per the Gary Provost principle in `../../tubecraft/references/retention-mechanics.md`: judge the drone, not the count. A run of same-length sentences that reads monotone fails; a deliberate enumeration ("Rent. Insurance. Payroll.") does not, because D1, the scanner doctrine, and humanizer H5 all protect it as speech. Put each sentence on its own line; outside enumerations, the right edge should look jagged, not straight.
  **Pass:** no monotone drone, and the rhythm survives a read-aloud.

- [ ] **B7. Point ordering (list videos).** Second-best point opens, best point sits in the middle, third-best closes. One exception: a ranked countdown legitimately saves #1 for last, because the reveal itself is the open loop.
  **Pass:** ordering matches, or the countdown exception genuinely applies.

- [ ] **B8. No dead sections.** Every section earns its place on the ladder and the promise map.
  **Pass:** cutting any section would visibly break the A5 promise map or drop a loop.

- [ ] **B9. Retention killers.** Sweep the spoken copy for the four killers named in `../../tubecraft/references/retention-mechanics.md`:
  → **Repetition disguised as emphasis:** the same point restated with the wording shuffled.
  → **Unnecessary qualifiers:** "I think this might potentially" stacks that drain every claim they touch.
  → **Obvious statements:** announcing the next point instead of making it.
  → **Throat-clearing:** "so, um, basically" wind-ups before the actual sentence.
  Also check the close: a script that signals the ending before the last payoff ("so that wraps up," a summary wind-down), continues past the final payoff, or parks a CTA after it is a finding. The script ends AT the final payoff with the next-video handoff woven in; CTAs live mid-content per `../../tubecraft/references/ending.md`.
  Compare the close with the body, not just with the previous ending. Rewording already-delivered facts is still a recap, even after removing an aphorism. A synthesis may reuse necessary facts when their connection supplies an answer or consequence the body has not yet delivered; name that contribution. Apply H18 to earlier mentions too.
  **Pass:** zero of the four in spoken copy, and the close ends at the final payoff with no ending signal before it.

## Group C - Red-Tape

- [ ] **C1. Connecting thread.** Grab any sentence at random and trace it back to the spine, the one idea the video exists to pay off. "Also..." and "Another thing..." orphan ideas fail.

  **Fails because:**
  ```
  "Also, fun fact, the founder once spent a whole summer living in his car."
  ```
  If the spine is how the product beat its market, the car summer is an orphan. Tie it to the spine or cut it; an interesting line that connects to nothing still fails.
  **Pass:** every sampled sentence traces to the spine. Zero orphans.

- [ ] **C2. Easy to follow.** Read the narration without headings or the outline supplying meaning. Every pronoun and callback has an audible antecedent, every section joins the previous one, and the intended viewer can follow the explanation on the first listen. Explain difficult material without removing the details that make it true. One ambiguous callback or missing explanatory step is a finding even below the Humanizer's density thresholds; quote it and explain what the listener cannot follow.
  **Pass:** one clean read-aloud, start to finish, no stumble and no re-read.

- [ ] **C3. Identification.** The script names the viewer's exact situation in the viewer's own words, the vocabulary your comments and your niche actually use, not problems you assume they have.
  **Pass:** at least one moment where the target viewer would think "that is exactly my situation," phrased in their language.

- [ ] **C4. Perspective shift (only when the approved premise promises to overturn a belief).** The script states the conventional wisdom, challenges it, lands a new frame, then proves the frame. The viewer's belief at the end differs from their belief at the start. For neutral comparisons, straightforward explanations, or fiction without that promise, mark C4 N/A and name the approved promise instead. A5/C5 still check that promise; a plot twist alone does not require a conventional-wisdom argument.
  **Pass when applicable:** all four beats present and in that order.

- [ ] **C5. Payoff delivered as promised.** The structure the hook promised plays out exactly: promised "five signs" means five signs as sections, numbered honestly, none skipped or doubled. The grand payoff lands through the final insight itself and pushes understanding past the obvious. The close goes straight to substance; it never announces the payoff or calls back to the promise ("that's what I promised you at the start" and its entire family fail on sight, because a payoff you have to point at did not land).
  **Pass:** promise kept 1:1, payoff delivered rather than narrated, close is substance.

## Group D - Voice + Anti-slop

This group leans on the two sibling files and the scanner. Open them and run from the open file; never run this group from memory of what they say.

Run order inside the group: D3 machine pass first, then D1 sentence by sentence, then D2 in clusters, then the D7 counts, then assemble the D4 evidence.

- [ ] **D1. The shape test, per `../../tubecraft-voice/references/voice-anchoring.md`.** Every sentence of spoken copy gets the question: "Does the narration in your anchor sample ever build a sentence like this?" Judge the shape, not the quality; reading well is exactly how bad lines survive. Hunt the four written-not-spoken tells by name: **Movie Trailer**, **Wise Narrator**, **Staccato-Robotic**, **Reading-Not-Speaking**. Enumerations, live-demo narration, and self-corrections are real speech, leave them alone. The fix is register translation, never de-clawing: the jolt, the proof, and the planted tension all survive, only the delivery changes. If the fix made the line weaker, the fix is wrong; translate again.
  On a host-led script, judge the host's first-person lines against the host persona card and any host references, not a narrator anchor.
  **Pass:** every spoken sentence fits the anchor's spoken register, with conspicuous written-register patterns repaired and natural variation allowed; the sample is not an exhaustive grammar.

- [ ] **D2. The H1-H19 sweep, per `../../tubecraft-humanizer/references/humanizer.md`.** Run the catalog and its mechanical sweep against the spoken copy. Preserve the channel language, names, required symbols, and sourced quotations. Judge density-tier patterns in clusters and apply the stated exceptions. Compare recurring rhetorical patterns across sections even when their wording differs; useful recurring terms are not the same fault. Use the relevant H10/H17/H18 criteria, with D7's existing limits for antithesis and aphoristic closers. A scan that leaves the narration flat has failed even with every pattern gone. After the repair round, read the changed text under the fix-text procedure; report remaining problems rather than repeating the whole audit indefinitely.
  **Pass:** no cluster stands, zero mechanical artifacts, and the copy still sounds like a person.

- [ ] **D3. The machine-ban check.** Sweep against the machine list in `../../tubecraft-humanizer/references/humanizer.md`, then judge shape candidates using D1. With a terminal, `python3 ../../tubecraft-humanizer/scripts/trailer-voice-scan.py your-script.md` provides counts and excerpts. It reads likely narration paragraphs, so inspect its coverage; zero paragraphs inspected cannot clear a draft. Resolve the linked scanner path to an absolute path before execution; it belongs to the Humanizer skill.
  Without Python, read the machine list and scan the narration directly. Tool availability does not change the craft criteria. Record whether the evidence came from the scanner or a text read.
  **Pass:** zero machine-tier phrases in spoken copy, every shape flag adjudicated by quoted rule, and zero emdashes anywhere in spoken copy (H15 rides on this check).

- [ ] **D4. Quoted evidence, mandatory.** A Group D result must QUOTE which anchor shapes it validated the script's voice against: name the anchor (whose transcript, which upload), quote two or three sentence shapes from it verbatim, and set at least one script line next to the anchor shape it matches. This holds even when the finding is "clean." On a host-led script, the host's on-camera lines are also checked against the persona card and the setup reference the voice anchor came from. A D entry that reads "checked, fine" with no quotes is a rubber stamp and does not count as a pass: re-run the group and bring the quotes.
  **Pass:** the verdict block's D line carries the anchor name, the quoted shapes, and a matched script line.

- [ ] **D5. Numbers honest.** Every number in the script is specific, real, and sourced. No invented stats, no suspiciously specific fake numbers (a "47%" or a "37 days" that appears in no source is a known generated-copy tell), no dressing a real number up as something rounder and more dramatic. Like D4, this gate carries an artifact, mandatory even when clean: the verdict block's D5 sub-line lists every number and statistic in the script with its named source. A number with no nameable source is a finding by definition, so a bare "numbers clean" with no ledger is a rubber stamp and sends the audit back to D5. The source has to be a specific, on-screen-citable artifact (a named report with its publisher and year, a named study, a screenshot in the research notes, the primary page the figure lives on), never a category that names nothing: "industry reports," "a study," "studies show," "recent data" is the H14 weasel-attribution dodge, and in the ledger it counts as no source at all. If the ledger entry would not survive being put on screen as the citation, the number fails D5. A clearly framed example ("say you're 30 and earn $60,000") is not a statistic: it passes when the line says it's an example, and the ledger lists it as EXAMPLE.
  The fix depends on which kind of number it is:
  → An unverifiable-but-plausible number the video does not lean on gets cut or reworked as a numbered fix (FIX-THEN-PASS).
  → An invented fact the video LEANS ON, or a number that still fails after you claim to have checked its source, is a HOLD: editing cannot make an invented fact true.
  D5 also runs in reverse (H19 in `../../tubecraft-humanizer/references/humanizer.md`): a vague quantity word ("a lot," "many," "countless," "numerous," "tons of") standing where the brief or the PROOF BANK holds the exact verified figure is a D5 finding, spend the number. The reverse-check never licenses inventing a number the research does not hold; a vague word with no verified figure behind it is H19's judgment call, not a D5 fix.
  **Pass:** every number traces to a named source you could put on screen, the D5 ledger on the verdict block proves it, and no vague quantifier stands where the research holds the real figure.

- [ ] **D6. The master anti-slop checklist.** Run the ANTI-AI SLOP CHECKLIST (Patterns 1-8) in `../../tubecraft/references/anti-slop.md` against the spoken copy, from the open file, not from memory. H1-H19 and the scanner do not cover all eight: the "Most people..." / "Most founders..." opener (Pattern 3), the max-one "it's not X, it's Y" reframe (Pattern 4), and the empty-emphasis words (Pattern 6: powerful, transformational, revolutionary, game-changing) each live only on the master list, so a sweep that skips it lets them ship. Pattern 4 is counted the way D7 is, from evidence: quote every reframe instance found on the D6 line, and write a clean result as "0 found, full scan," never a bare "clean" (a Pattern 4 call with no quoted evidence is the confabulated-count failure mode D7 documents). Judge by the same cluster logic as D2, and honor the master's own carve-outs (one contrast per script, colons on the phrase not the punctuation).
  **Pass:** zero uncovered master-list patterns stand in spoken copy.

- [ ] **D7. Antithesis and aphorism density, counted from a ledger.** These two shapes read well line by line, which is exactly how they slip past every other check and stack up until the whole script has the same polished cadence. The counting discipline is extract-then-count, never count-from-memory: re-read the full spoken copy paragraph by paragraph IN THIS PASS, and write the ledger first, one line per instance found, each line quoting the instance (up to ~12 words) with its section. The two counts are the length of that ledger, nothing else. This gate's known failure mode is the confabulated count: an audit run from memory writes the number it expects ("1, threshold ok") while the page holds five. The ledger makes that impossible to do silently, because you cannot quote five instances and then report one. Count both shapes across the full spoken copy:
  → **Antithesis constructions.** The whole family, not just the literal phrase: "it's not X, it's Y," "it wasn't A, it was B," "survived nine years of one thing and lasted six weeks in another," and any mirrored-clause contrast built for balance. The literal "it's not X, it's Y" reframe stays capped at one per script by Pattern 4 in `../../tubecraft/references/anti-slop.md` (D6 enforces that); D7 counts the full family that Pattern 4's wording does not reach.
  For each antithesis entry, identify the paired clauses and their mirrored delivery. Negation or differing facts alone do not establish that shape. A plain material distinction ("The sample is copper, not plastic"), an analogy's stated limit, or a necessary source qualification is not a D7 hit unless its delivery also meets the construction above. Factual accuracy does not exempt an actual mirrored construction, and D6's literal-reframe cap still applies.
  → **Aphoristic closers.** Paragraphs that end on a balanced, quotable verdict sentence, the poster-ready shape `../../tubecraft-humanizer/references/humanizer.md` names as H10 aphorism formulas.
  **Threshold:** at most 2 antithesis constructions per script, at most 1 aphoristic closer, and never either shape in two adjacent paragraphs. Over the threshold is a finding: keep the strongest single instance and rewrite the excess into plain statements. The substance survives every rewrite, the claim, the numbers, the actual contrast between the two facts; only the balanced delivery goes. This is H10's own carve-out made countable: one earned aphorism at the climax can stay, a pattern of them cannot, and the same license covers one sharp antithesis.
  Do not split a fluent factual distinction into choppy sentences solely to lower this ledger; D1's register-translation test still governs the repair.
  **Mechanical candidates:** account for every scanner or slop-check antithesis/reframe hit as accepted into the confirmed ledger or rejected with a reason, using the definitions above. Only confirmed entries count toward the thresholds; their count may be lower than the scanner's hit count. For example, "With less than 10 volts, more than 2 amps can flow through this wire" is a quantity condition, not paired contrast clauses, so reject that hit without rewriting the explanation. Complete the by-eye scan too: zero mechanical hits do not clear the script.
  Why this gate exists, in one line: a single sharp antithesis or one earned aphorism is craft, but the same shape closing every paragraph is the tell, because real speech has flat sentences and clunkers between the sharp ones.
  **Pass:** both counts at or under threshold, no adjacent-paragraph repeats, and the D7 line on the verdict block carries the counts WITH the ledger lines that produced them. A D7 line carrying bare counts and no ledger is invalid, clean or not; the audit goes back to D7. A clean result is written as "0 found, full scan," which is a claim that the scan happened, never an assumption that it did.

## Group E - Authenticity

This is TubeCraft's internal originality review. Its score and thresholds are editorial checks, not YouTube rules or a prediction of monetization approval. YouTube evaluates the channel and the finished content; a script alone cannot prove video-level compliance. See `../../tubecraft-authenticity/references/authenticity.md` and [YouTube's current monetization policy](https://support.google.com/youtube/answer/1311392).

→ **Inauthentic content:** mass-produced or repetitive content can be ineligible for monetization.
→ **Reused content:** republishing material without sufficient original contribution can also be ineligible.

- [ ] **E1. Uniqueness signals: score out of 7, pass at 5 or more.**
  → **Original research:** facts, quotes, or data NOT found on page 1 of Google for this topic.
  → **Unique angle:** a perspective different from the top 5 existing videos on the topic.
  → **Editorial voice:** the narration opines, judges, and reacts, instead of only reporting facts.
  → **Specific sourcing:** at least 3 named sources, said in the narration or shown on screen, never vague "studies show." A host names out loud the ones the argument rests on; the rest can go on screen.
  → **Non-obvious connections:** the script links facts or events in a way that is not immediately obvious.
  → **Original structure:** not the same chronological or listicle skeleton as the most popular video on the topic (`../../tubecraft/references/rotation.md` keeps this from recurring across your own uploads too).
  → **Human review evidence:** you personally reviewed and edited the script; it is not raw model output.

  **Score only from evidence in front of you.** A signal scores its point only from evidence present in the session, the research notes, the reference pull, the sources actually woven into the draft. The page-1 and top-5 signals ("not found on page 1 of Google," "different from the top 5 existing videos") score from the research-and-ideation brief's logged searches: the PROOF BANK, the outlier pull, and the top-5 comparison ARE the live search this step needs, so a signal backed by that documented session evidence scores its point. A signal scores 0 only when NO research-step evidence for it is present in the session, the same "claimed vs. true" logic as the Raising a low E1 score list below. Human review evidence scores its point when the user picked the angle, changed the outline, or edited the draft in this session; with none of those it scores 0. Never award a point for a signal you cannot see the evidence for.
  **Pass:** 5 of 7 or better, counting only evidenced signals. The score, which signals passed, and which scored 0 for missing evidence, goes on the verdict block's E line.

- [ ] **E2. Red flags: must be ZERO.**
  → **Template scripting:** the script reads like fill-in-the-blank where only the topic name changes.
  → **Duplicate publishing:** this script, or a near-identical version, going out on multiple channels.
  → **Bulk pattern:** repetitive, minimally differentiated videos across the supplied batch or channel. Five similar videos in a day is an internal prompt to investigate, not an official platform threshold.
  → **Verbatim copying:** sentences lifted word-for-word from an existing video's transcript.
  **Pass:** 0 of 4. One red flag fails the group regardless of the E1 score.

- [ ] **E3. Reference-clone check.** Modeling a reference is not permission to clone it. If the title or structure closely mirrors the reference, confirm the ANGLE, editorial reasoning, and sourcing make an original contribution. Mirroring all three is an internal clone finding requiring a new angle, regardless of prose quality; it is not an official policy verdict.
  **Pass:** the video makes an original contribution with its own angle, voice, and evidence. This finding does not decide copyright or monetization eligibility.

- [ ] **E4. Finished-video evidence (only when a render is supplied).** Inspect whether the visual sequence and production add original value and whether they match the narration. Record the custom contribution actually visible. A planned voiceover, thumbnail, or edit is not evidence of a completed one; synthetic narration by itself does not decide eligibility.
  **Result:** supported, fix needed, or NOT RUN if no render was reviewed. State this separately from the script finding.

**Raising a low E1 score (the fastest signal fixes):**
→ Add editorial commentary: react to the facts instead of only reporting them. The reaction is the part a viewer cannot get from a summary.
→ Add original analysis: connect two facts nobody else covering the topic is connecting.
→ Research past page 1: if every fact comes from the first result, the script will sound like every other script on the topic.
→ Vary the structure against the topic's most popular video, and against your own recent uploads.
→ Edit the script yourself: 15-30 minutes of your own edits moves the human-review signal from claimed to true.

**Channel-level watch signals (not per-script checks, monitor them):**
→ Monetization application denied for "reused content" → audit all recent scripts against E1-E3, then appeal with evidence of original work.
→ Comments saying "this sounds AI" or "heard this before" → re-check recent scripts for template patterns, add editorial voice.
→ Similar view counts or falling impressions → inspect analytics and any actual Studio notice; those numbers alone do not establish a policy action.
→ A warning or monetization rejection → read the exact notice and current appeal guidance before choosing an action. Do not recommend deleting videos before an appeal; YouTube evaluates appeals on the channel's current state.

Original research, substantial commentary, and deliberate production are useful creative contributions. None guarantees a platform outcome.

## Group F - Front-end & craft

Added 2026-08-04. Groups A-E grade the drafted script; this group checks that the front-end actually ran and enforces the craft A-E miss. Check F1-F2 against the viewer and Grand Payoff chosen at brainstorm, carried in the brief and approved with the outline for full drafting; the craft items (F3-F8) are self-contained below, so grade each from its own check text. Run it after E. Several checks are GENRE-SCOPED (marked): mark N/A with a one-word reason rather than forcing them.

- [ ] **F1. Front-end ran.** The intended viewer was chosen, audience evidence was separated from assumptions, and this video's alternatives were considered before choosing a structure. Missing comments must be disclosed, never fabricated. *(../../tubecraft-brainstorm/references/audience-and-brainstorm.md)*
- [ ] **F2. Grand Payoff named at ideation.** The single reason-to-watch-to-the-end was chosen before structuring, not retrofitted (a payoff reverse-fitted to a structure is where Grand-Payoff-Betrayal is born; ties to B4).
- [ ] **F3. Hook conveys Target + Transformation + STAKES.** Colour-code test: every hook sentence maps to one, and Stakes is actually present (A1's First-50 can pass without it). No over-explaining; no unreasonable assumption (say WHY a number/feat is impressive); credentials <= 1 line.
- [ ] **F4. Objections surfaced + busted in the copy** where the topic invites skepticism (from the objections in the research brief, or the other side's case in a Take). A lone "objections?" note is not a pass.
- [ ] **F5. Reverse the order of information.** No mini-payoff is stated before its setup: build tension, let them try to figure it out, then reveal. (Educational / listicle especially.)
- [ ] **F6. Viewer relevance.** The explanation meets the chosen viewer at their actual knowledge level and answers the question they came for. Use sourced audience language when available. Entertainment need not invent a pain point, and hypothetical audience wording is not an exact quotation.
- [ ] **F7. Show, don't tell** *(Traditional / editor + B-roll only, N/A for pure narration / Vidrush):* flag any over-explaining VO a visual + one line could carry.
- [ ] **F8. Thematic payoff** *(narrative / personal-brand only, N/A otherwise):* a running theme planted at the open and paid off at the close (reframe = transformation, reaffirm-with-a-twist = confirmation). This is an emotional bookend, NOT a promise-callback.

**Pass:** every applicable check clean; N/A the rest with a one-word genre reason. Add an F line to the verdict block.

## Output-mode scan

Mandatory in every complete-script review, alongside Group D. For local rechecks, repeat the affected mode checks. Read [output modes](../../tubecraft/references/output-modes.md), then inspect the actual requested deliverable:

- **Traditional editor-ready:** read [visual scripting](../../tubecraft/references/visual-scripting.md). Check structure timestamps, specific visual cues every 3-5 lines, text on screen for key facts/names, and source/timestamp notes for supplied clips. Preserve niche-specific pacing under scope and authority. A cue-free editor-ready script needs a numbered fix even when its narration passes A-F.
- **Vidrush:** read [Vidrush requirements](../../tubecraft/references/vidrush.md) and the model table in output modes. Narration contains only speakable prose: no cues, timestamps, labels, URLs, planning headers, or review text. Check visual keywords, spoken list/chapter numbers, the remaining TTS rules, and the selected model's applicable language, format, and runtime limits. The Four Pillars brief stays separate; Persona I needs no brief. Verify current capabilities before a batch as the production guide requires.
- **Narration-only for another destination:** follow the request and channel conventions. Editor-cue checks are N/A for this extract; Vidrush restrictions apply only when Vidrush is the selected destination. A generic TTS-cleaning request does not change the destination.

Record the selected mode/deliverable and checks performed on the Mode line. Number observed violations with the other fixes; missing required mode evidence is NOT RUN and leaves the verdict PARTIAL REVIEW. Narration length and em-dash checks remain governed by the existing length rule and D3. A text check of production directions is not a finished-render review.

## Verdict block

Every audited script ends with this fenced block, filled in. One line per group: the finding, or "clean." Five lines carry a mandatory artifact even when clean, and a clean line missing its artifact sends the audit back to that group: the A line quotes sentence one, the B line lists the loop ledger, the D line carries the quoted anchor evidence, D5 lists every number with its source, and D7 carries its two counts with the ledger lines that produced them (bare counts with no quoted instances are invalid). Number the fixes consecutively across all groups (1, 2, 3...) so the block reads as one work order.

```
REVIEW: SUBAGENT | SAME CHAT
CANDIDATE: [draft name or revision]
LENGTH: [user target/range; allowed bounds; final narration count; method; WITHIN BOUNDS | FIX NEEDED | UNVERIFIED]
VERDICT: PASS | FIX-THEN-PASS | HOLD | PARTIAL REVIEW
- A Hook:         clean, or the finding + numbered fix. Always: sentence one = "...", hook words = N, turn = [But / However / equivalent]
- B Retention:    clean, or the finding + numbered fix. Always: loop ledger = [loop 1 opens L__ closes L__; loop 2 opens L__ closes L__; ...]
- C Red-Tape:     clean, or the finding + numbered fix
- Promise map:    [hook promises X, Y, Z] -> [X = Section _, Y = Section _, Z = Section _] (A5/C5)
- D Voice:        clean, or the finding + numbered fix. Always: anchor = [whose transcript, which upload], shapes quoted = "..." / "...", matched line = "..."
- D5 Numbers:     [number 1 = source; number 2 = source; ...] or "no numbers in script"
- D7 Antithesis:  [N confirmed antithesis constructions, M confirmed aphoristic closers; threshold ok, or the finding + numbered fix. Ledger = ["..." (Section _); ...] or "0 found, full scan". Mechanical candidates = [each accepted into the ledger or rejected with a reason, or NOT RUN]]
- E Authenticity: [X/7 signals, N red flags] clean, or the finding + numbered fix
- F Front-end+craft: [F1-F8; N/A where genre doesn't apply] clean, or the finding + numbered fix
- Mode:           [selected mode/deliverable; checks performed; findings + numbered fixes; N/A reasons and missing evidence]
- Fix-text:        [changes read with surrounding joins, or no edits]
- Not run:         [missing comparisons, render, or other evidence; never silently cleared]
- Files used:      [files and sections actually read/applied; identify partial or unrecovered reads]
```

The Files used line lists which skill files were actually opened and applied across the whole script's production, from research through this audit, not just the files this audit consulted. A skipped part of the system shows up on the block instead of staying invisible. A reviewer that only saw the writer's notes marks those files "claimed by the writer".

A filled example before its repair pass (hypothetical, not a real source receipt):

```
VERDICT: PARTIAL REVIEW
REVIEW: SAME CHAT
CANDIDATE: hypothetical-example-draft-1
LENGTH: UNVERIFIED; this hypothetical excerpt supplies no complete narration to count
- A Hook:         clean. Sentence one = "This channel made $40,000 in a month with zero subscribers."; hook words = 82; turn = But
- B Retention:    1. Section 3 payoff closes with no new loop for ~40s (Payoff Void). Open the Section 4 question inside 10s of the payoff. Loop ledger = [subscriber-count loop opens L1 closes L58; how-they-did-it loop opens L12 closes L94; the-catch loop opens L60 closes L140]
- C Red-Tape:     clean
- Promise map:    [hook promises the $40k proof, the three-step method, the catch] -> [$40k = Section 1, method = Sections 2-4, catch = Section 5]
- D Voice:        2. One Wise Narrator verdict sentence in Section 2, translate per D1. Anchor = my last 3 upload transcripts; shapes quoted = "Rent. Insurance. Payroll. That's where the money went." / "It took ten years. Twelve, actually."; matched line = the Section 1 cost rundown.
- D5 Numbers:     [$40,000 = the channel's YouTube Studio revenue screenshot published in its own community post, in the research notes; 30 days = the upload timeline in the same notes; 0 subscribers = the channel page at record time]
- D7 Antithesis:  [2 confirmed antithesis constructions, 1 confirmed aphoristic closer; threshold ok, none adjacent. Ledger = ["it wasn't the niche, it was the packaging" (Section 2); "ten years to build, six weeks to copy" (Section 4); closer = "the fastest way to $40,000 was refusing to chase it" (Section 5 climax, kept per the H10 carve-out)]. Mechanical candidates = 1, the Section 2 reframe, accepted into the ledger; no rejected hits]
- E Authenticity: [5/7 signals, 0 red flags] clean (missing: original structure; human review scored 0 pending user edit pass. Page-1 and top-5 signals scored from the session research pull, the PROOF BANK and top-5 comparison, not a memory guess)
- F Front-end+craft: audience, payoff, and applicable F1-F8 checks documented in the brief
- Mode:           NOT RUN; this hypothetical excerpt supplies no complete production document
- Fix-text: pending the two numbered repairs
- Not run: E4 finished-video review; no render supplied
- Files used:      ../../tubecraft-research/references/research.md, ../../tubecraft-brainstorm/references/audience-and-brainstorm.md, ../../tubecraft/references/method-index.md, ../../tubecraft/references/structures.md, ../../tubecraft/references/hook-bank.md, ../../tubecraft/references/niche-hooks.md, ../../tubecraft/references/rotation.md, ../../tubecraft/references/retention-mechanics.md, ../../tubecraft/references/ending.md, ../../tubecraft-voice/references/voice-anchoring.md, ../../tubecraft-humanizer/references/humanizer.md, greenlight.md, ../../tubecraft-humanizer/scripts/trailer-voice-scan.py
```

**Verdicts and completion:**

→ **PASS.** All applicable script criteria are supported on the named candidate and the fix-text read is complete if edits occurred. No unresolved source claim is present in final narration. E4 may remain NOT RUN until a render exists; say that the script review does not certify the video.
→ **FIX-THEN-PASS.** A working status for local repairs, never a promise that the next draft passes. Make the repairs, read each changed passage in context, and recheck affected criteria. If unresolved after that round, report FIX NEEDED or HOLD and explain the remaining action.
→ **PARTIAL REVIEW.** Required evidence was unavailable, such as a voice anchor (no reference transcript and no user sample). A new channel with no uploads is not missing evidence. Report supported findings separately; do not present this as an unqualified Greenlight pass.
→ **HOLD.** A structural problem that editing cannot patch. HOLD triggers:
  → The hook promises a video the body does not contain (bait-and-switch). No sentence-level edit fixes it; the video has to be re-planned.
  → A fabricated source or event anywhere in the script, or an invented number the video leans on, or a number that still fails after a claimed source check (per the D5 boundary). Editing cannot make an invented fact true. An unverifiable-but-plausible decorative number the video does not lean on is a FIX-THEN-PASS cut, not a HOLD.
  → The script is its reference with the nouns swapped: angle, structure, and sourcing all mirror it (E3 failed on all three fronts).
  → No spine: sentences do not trace to one connecting thread (C1 fails across the script, not in spots).
  → A Group E red flag that is not a line edit: a duplicate-publishing plan or a bulk pattern has to change at the channel level, and no script edit resolves it.
  HOLD means back to the outline or back to research. Re-enter the workflow at the step that failed, and the new draft takes the full audit from the top.

**Fix-text read.** Verify the revised passage still says the same true thing, retains its evidence and necessary qualifiers, and connects to the sentences before and after it. Compare the revised wording with both the previous passage and its source: a punchier verb must not invent an action or motive, a shorter line must not enlarge the claim, and removing filler must not remove warranted uncertainty or a necessary causal step. After a cut, read both surviving sides. If the edit changes the title promise, source claim, or ending, revisit that part of the promise map too.

For a changed ending, recheck B9/C5 and H18 against the body, the last paragraph, and their join within this same fix-text read. Replacing a stylized closer with a plain recap does not clear the ending. If no supported payoff remains, report FIX NEEDED or return to structure rather than inventing a new fact to finish it.

**All generated prose is in scope.** Apply the same evidence and humanizer standards to briefs, outlines, production notes, and packaging. Useful headings, checklists, and format labels are allowed; they must not hide missing reasoning or substitute for narration.

**Delivery.** Put the clean script in its own block or file. Keep the brief, sources, review, and rotation log outside the spoken text. Traditional production cues stay in the Traditional document. Vidrush's narration field contains narration only.

---

**TubeCraft** - The last gate between a draft and a script.


---
