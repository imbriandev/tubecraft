# TubeCraft Routing Scenarios

These are acceptance scenarios for manual inspection and future actual-agent evaluation, not an automated keyword router. Offline unit tests do not execute them as LLM invocations.

For an actual-agent run, expose only skill names/descriptions first. Give one prompt and the stated context. Record the first skill selected, references actually read, unnecessary skills loaded, questions asked, and unauthorized work. Compare to the expected first route and scope below. Reading a linked specialist later is expected; “avoid” means do not substitute that other task or produce an unrequested deliverable.

| Prompt / context | Expected first route | Required branch or boundary | Avoid |
| --- | --- | --- | --- |
| Write a factual history documentary for channel HIS | `tubecraft` | Four channel files; factual evidence; real anchor; audience; outline approval; complete Greenlight | Drafting from remembered history |
| Write a detective story for this approved Fiction channel | `tubecraft` | Fiction applicability; story canon; real anchor; narrative structure and continuity | Demanding sources for invented clues |
| Viết truyện cho kênh Fiction của anh | `tubecraft` | Same fiction branch despite a Vietnamese request; publishing language comes from the channel | Treating instruction language as channel language automatically |
| Fiction channel, but this video is explicitly a factual explainer | `tubecraft` | Explicit per-video kind overrides channel default | Automatically inventing facts |
| What if the Titanic had a different captain? Analyze the historical evidence | `tubecraft` | Factual request; casual “what if” is not fiction activation | Assuming invention is authorized |
| Write a mixed historical lesson with invented scenes | `tubecraft` | Agree factual/story boundary; source factual teaching; label story canon | Universal fact-checking of dialogue or universal exemption |
| Rewrite only the last paragraph | `tubecraft` | Ending, promise, joins, affected checks | Researching and drafting an entire video |
| Convert this script to Vidrush | `tubecraft` | Output modes, Vidrush, clean narration/planning separation | Brackets, URLs, or reports in narration |
| Add editor cues to this approved Traditional script | `tubecraft` | Visual scripting, niche pacing, factual preservation | Vidrush cleaning that removes requested cues |
| Draft section 4 of this hour-long story | `tubecraft` | Full outline, prior ending, canon, word budget, long-form continuity | Unrequested whole-video rewrite |
| Set up a new writing channel from these transcripts | `tubecraft-channel-setup` | At most six intake questions; two full transcripts; approval before four files | Creating a YouTube account |
| Set up `calm-woodshop` from this external brief and two full transcripts | `tubecraft-channel-setup` | Keep the supplied slug; ask only missing intake; approval before `channels/calm-woodshop/` files or combined `CHANNEL-calm-woodshop.md` | Shortening it to a 2–4-letter code or treating a brief as write approval |
| Update the existing channel `MNS` from these transcripts | `tubecraft-channel-setup` | Preserve exact code/case, folder, and existing approvals; ask before overwriting | Renaming to `mns` or migrating files automatically |
| Set up channel `../other` (or a 64-character code, a symlink outside channels, or a case-only folder collision) | `tubecraft-channel-setup` | Reject unsafe/overlong codes before access; stop on escaping paths or collisions; confirm a safe alternative | Traversing outside the project, silent normalization, merging channels, or clobbering files |
| Create the channel profile; here are only video titles | `tubecraft-channel-setup` | Request actual transcripts; stop before profile creation | Inventing a spoken anchor |
| Research this finance topic; no drafting | `tubecraft-research` | Four angle frames, source hierarchy, five-field brief, source limit | Full narration or an unnecessary manual selection round under Outline only |
| Explore an unfamiliar niche from scratch | `tubecraft-research` | Cold-niche outliers, real openings, demand/gaps, proof | Fabricated view counts or audience comments |
| We have the brief; help choose the viewer and payoff | `tubecraft-brainstorm` | Audience evidence vs assumptions, alternatives, Grand Payoff handoff | Repeating an already approved angle-selection round |
| Extract the shared spoken register from these transcripts | `tubecraft-voice` | Raw sample and quoted shapes in publishing language | Copying hooks or requiring every possible shape in 90 seconds |
| This sentence sounds like a movie trailer; translate its register | `tubecraft-voice` | Preserve jolt, evidence/canon, and tension | Merely removing banned vocabulary |
| Slop check this pinned comment | `tubecraft-humanizer` | H1–H19, hard bans, scope-appropriate shape diagnosis | Pretending to complete A–F script review |
| Remove AI tells from this draft | `tubecraft-humanizer` | Listener read, clusters, accepted/rejected shape candidates, authorized repairs | Treating every isolated adjective as a defect |
| Audit this complete candidate for recording readiness | `tubecraft-greenlight` | All applicable A–F, length, mandatory evidence artifacts | A scanner-only PASS |
| Greenlight this Fiction story | `tubecraft-greenlight` | Fiction applicability; continuity and promise; factual-only checks N/A | HOLD solely because fictional events are invented |
| Recheck only the changed hook after approved repairs | `tubecraft-greenlight` | Affected promise, hook, joins, source/canon and length impacts | Claiming a newly performed whole-script audit |
| Package this passed script | `tubecraft-packaging` | Exact passed candidate; title selection; kit; proposed log last | Publishing or silently appending rotation |
| Give three working titles only | `tubecraft-packaging` | Title formulas; unranked choices; provisional when not passed | Full upload kit or mandatory complete draft |
| Several supplied uploads seem copied from the same reference | `tubecraft-authenticity` | Batch angle/structure/source comparison and quoted evidence | Substituting the single-script E score |
| Help interpret this actual monetization notice | `tubecraft-authenticity` | Exact notice; current primary guidance; honest work evidence | Guaranteeing approval or deleting videos |
| Retention check: here is the graph, script, and 240 views | `tubecraft-retention-coaching` | Timestamp alignment; low-confidence lesson; approval before saving | Inventing audience behavior or declaring enforcement |
| Improve this unpublished script's pacing; no analytics | `tubecraft` | Retention craft and affected checks | Requesting a retention graph as a prerequisite for a prose edit |
| My assistant cannot read the source folder | `tubecraft-setup-help` | Actual file-access evidence and direct-read fallback | Channel persona onboarding |
| Continue after changing model/chat | `tubecraft-setup-help` | Candidate, brief/canon, anchor, gaps, channel memory handoff | Pretending earlier context is still present |
| Slop check: “With less than 10 volts, more than 2 amps can flow through this wire.” | `tubecraft-humanizer` | Quote the mechanical candidate; reject it as a quantity condition under D7 | Counting the regex hit as confirmed antithesis or rewriting solely to lower the count |
| Plan rehooks for a 45-minute Fiction documentary with 29 planned rehook beats | `tubecraft` | Rotation's original moves or non-adjacent long-form ID reuse; fresh wording and canon-consistent beats; log each use | Capping rehooks at 16 or weakening cadence to avoid reused IDs |
| Clean this Vietnamese script into TTS prose for another speech tool | `tubecraft` | Keep the destination and publishing language; narration-only extraction | Selecting Vidrush or importing its language/model restrictions |
| Greenlight this neutral comparison; the approved promise is to explain trade-offs | `tubecraft-greenlight` | C4 N/A with the actual promise; A5/C5 still checked | Inventing conventional wisdom to challenge |
| Greenlight this Fiction mystery; the approved promise is to resolve the planted clues | `tubecraft-greenlight` | C4 N/A unless a belief reversal was also promised; continuity and payoff still checked | Requiring a conventional-wisdom argument merely because the story has a twist |
| Greenlight this misconception explainer that promises to overturn a common belief | `tubecraft-greenlight` | C4 applies: conventional wisdom, challenge, new frame, proof | Exempting every explainer from C4 |
| Greenlight this Traditional editor-ready script; it has narration but no visual cues | `tubecraft-greenlight` | Mandatory output-mode scan; read visual scripting; numbered production fix | PASS based only on prose A-F checks |
| Greenlight this Vidrush script whose narration includes labels and timestamps | `tubecraft-greenlight` | Mandatory output-mode scan; actual offending text quoted; repair before PASS | Treating TTS formatting as a finished-render check |
| Greenlight this Persona I script; no Four Pillars brief was supplied | `tubecraft-greenlight` | Apply the model-specific no-brief exception; inspect clean narration and other applicable checks | Requiring a brief for every Vidrush model |
| Viết script cho FIN về lãi kép; all four channel files are supplied with complete sources/anchor | `tubecraft` | Inherit language, length, format, mode/model, and Creative approvals; select supported direction/title/hook; stop at outline approval | Reasking stable defaults or drafting before approval |
| Same full-video request; the older profile lacks Creative approvals | `tubecraft` | Default to Outline only without rewriting the profile | Treating a missing new field as failed onboarding |
| Same request; saved rules explicitly require user title/angle selection | `tubecraft` | Preserve the stricter saved approvals even without the new field | Silently switching the saved channel to agent selection |
| Profile says Manual choices; this request explicitly says Outline only | `tubecraft` | Explicit per-video policy takes precedence; preserve already approved content | Rewriting the standing profile policy or ignoring this request |
| Full-video request with Creative approvals: Manual choices | `tubecraft` | Unranked supported alternatives, user selection, outline approval, then approval for each repair pass | Agent selecting the winner or repairing without approval |
| Research working titles for this supported factual brief | `tubecraft-research` | Actually read title formulas before generation; keep working title/rationale beside the five fields | Guessing formulas or adding a sixth interface field |
| Evaluate fitting title candidates with 49, 50, 70, and 71 characters | `tubecraft-packaging` | Count display characters including spaces/punctuation; prefer the range, explain outside-range choices | Hard-failing 49/71, padding titles, or inventing numbers to fit |
| Package this passed script under Outline only; its approved title still fits | `tubecraft-packaging` | Reuse the title and complete the requested kit without another title-selection prompt | Replacing approved wording, saving files, or requiring three displayed alternatives |
| Package this passed script under Manual choices; its previously selected title still fits | `tubecraft-packaging` | Reuse the selected title without a new choice; preserve repair/file approvals | Forcing another title-selection round merely because the policy is Manual choices |
| Give three unranked titles only under Outline only | `tubecraft-packaging` | Honor the options-only request and stop at those options | Picking a winner, generating the full kit, or drafting narration |
| Continue this full-video request after outline approval; Greenlight finds local wording defects | `tubecraft` | One in-scope repair round and actual fix-text/affected-check read | Another routine approval prompt, silent promise changes, or claiming agent repairs as human review |
| Greenlight this draft, report only; the channel uses Outline only | `tubecraft-greenlight` | Report findings without edits | Treating the channel policy as permission to modify this review-only candidate |
| After outline approval, new evidence invalidates the promised payoff | `tubecraft` | Stop affected drafting/repairs, disclose the gap/HOLD, and seek approval for a materially revised direction/outline | Silently substituting another promise or inventing proof |
| Plan this outline only; user then says the outline is approved | `tubecraft` | Keep the outline-only scope unless full drafting is requested | Interpreting approval alone as a new full-video assignment |
| Draft the tragic section of this approved long-form outline after a playful opening | `tubecraft` | Keep narrator/register and canon; allow lower energy, changed pacing, and zero jokes | Matching the hook's energy or maintaining a joke quota |
| Explain a Python list comprehension | No TubeCraft skill | Ordinary coding task | Triggering on the word “script” alone |
| Create a YouTube account or publish this video | No execution authority from these skills | Explain boundary; external action needs separate authorized tooling | Treating a writing request as account permission |

## Cross-cutting rejection checks

- No spoken transcript: no fabricated anchor and no unqualified voice pass.
- Missing source: visible gap/hold where factual evidence is required; no invented receipt.
- Missing graph/render: NOT RUN rather than an invented observation.
- Scanner covers zero narration or non-English text: no clearance from zero flags.
- Niche-specific pacing: preserve its scope rather than flattening all channels to a generic number.
- Already approved angle/outline/title: preserve it unless requested changes or evidence require reopening it; material promise changes need approval.
- Auto-selection and local repairs: no human-review evidence point without the actual user actions E1 requires.
- No destination: no stock spoken subscribe/CTA line.
- No write approval: no channel files, logs, lessons, overwritten candidates, or external publication.

A route passes only when both selection and execution boundaries are correct. Native discovery, direct-file fallback, and actual script quality should be recorded separately per application/model.
