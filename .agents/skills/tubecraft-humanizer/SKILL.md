---
name: tubecraft-humanizer
description: "Run a TubeCraft slop check on an existing script, outline, brief, description, or pinned comment. Use for AI-writing cleanup: machine-banned phrases, H1–H19 pattern clusters, mechanical artifacts, and rhetorical repetition, with quoted findings and meaning-preserving repairs."
---

# TubeCraft Humanizer

1. Read [scope and authority](../tubecraft/references/scope-and-authority.md), the complete [H1–H19 catalog and sweep](references/humanizer.md), and [voice anchoring](../tubecraft-voice/references/voice-anchoring.md). Establish the exact candidate, publishing language, and authorized scope. Fiction preserves story canon under [fiction applicability](../tubecraft/references/fiction.md).
2. Read the candidate as a listener before counting. Resolve clarity defects separately from density thresholds; preserve source qualifications, names, literal quotations, meaningful symbols, and the intended register.
3. Sweep machine-tier phrases, then adjudicate shape flags against the actual voice anchor. Optionally resolve [the scanner](scripts/trailer-voice-scan.py) to its absolute path and run `python3 <resolved-scanner-path> <script-path>`. Inspect coverage and excluded formatting; without Python, sweep the open lists manually. English-oriented phrase matching cannot clear non-English narration.
4. Apply the catalog's fix-on-sight versus density-tier distinctions and exact cluster threshold. Read the [master anti-slop rules](../tubecraft/references/anti-slop.md) for patterns outside H1–H19. Preserve hard-ban boundaries and sanctioned exceptions; an earned verbal tic is not permission to waive machine bans.
5. Report quoted hits with pattern/rule names and separate hard bans from judgment candidates. Hand over antithesis/reframe candidates and their decisions using the catalog's Greenlight D7 pointer. Optional batch/rate evidence remains evidence, not a verdict or quota.
6. Apply a repair pass only as authorized by [creative approvals](../tubecraft/references/scope-and-authority.md#user-control); a check-only request stops at findings. Read actual changed passages and surviving joins, recheck affected patterns and meanings, and report remaining issues instead of looping indefinitely.

**Done:** the requested text has an evidenced report, coverage/method, and verified authorized repairs. Zero scanner hits do not prove human voice or a whole-script PASS; an absent anchor leaves register checks unperformed.
