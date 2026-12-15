#!/usr/bin/env python3
# TubeCraft evidence scanner. It does not grade a script.
# Catches "trailer voice" and hard-banned AI-slop phrases before you hit record on the voiceover.
"""
trailer-voice-scan.py: pre-recording voice check for your TubeCraft scripts.

Flags candidate MOVIE TRAILER / WISE NARRATOR / STACCATO-ROBOTIC / READING-NOT-SPEAKING
shapes in the likely-spoken paragraphs of your script files.

DOCTRINE (do not skip): this scanner FLAGS, it does not FAIL. Every hit gets judged by
the shape test: "have you ever actually said a sentence with this shape?"
Expected FALSE POSITIVES that are real speech, leave them alone:
  - enumerations ("Save up. Pay cash. Stay out of debt." / "Number nine. Graz, in Austria.")
  - live-demo narration ("Now listen. This is before." / "Checks done. Now the satisfying part.")
  - natural self-correction ("I'm not. I'm wrong constantly.")
  - a verified verbal tic that's genuinely how you talk
Real POSITIVES look like: "Not smaller. Gone." / "The exhaustion is daily." /
"Monitoring is the thermometer. Execution is the medicine." / "you'll never look at X the same way"

The scanner reads plain text paragraphs and skips bullets, headers, cue lines and
bold-prefixed lines, including cue lines inside a paragraph. Paragraphs are separated by
blank lines. A file with no blank lines (one sentence per line) is read line by line and
grouped into blocks of 6 lines, and the output says so.
The phrase lists are English. On text that does not look like English the scanner says
so: its phrase flags then prove nothing, and the machine-ban read is done by hand.

Usage: python3 trailer-voice-scan.py your-script.md [more files or globs...]

Phrase rates (Channel Setup Step 3, Greenlight D1): count how often listed phrases appear
per 1,000 words of narration, across one or more transcripts or scripts:
  python3 trailer-voice-scan.py --rate "Now," "The problem was" -- transcript-1.md transcript-2.md
Add --words 1300 before -- to also print each phrase's ceiling for a positive script length
(rate x words / 1,000, rounded up, so a phrase the references use at all may appear once).
Matching ignores case and treats curly and straight apostrophes alike; punctuation inside a
phrase ("Now," with its comma) must match. The rate mode prints counts only, never a verdict.
"""
import re, sys, glob as g
from pathlib import Path
from collections import defaultdict

# HARD-BAN SLOP. These are ABSOLUTE in spoken copy. A verified verbal tic NEVER licenses one
# of these. Quirky personal tics stay, but phrases on THIS list never get written even if you
# say them in every recording. The ONLY sanctioned pivot is the literal "Let's get into it",
# max once, where it is your channel's earned convention.
HARD_BAN = [
 (r"\blet'?s dive(?: in| into)?\b|\bdive into it\b", 'HARD-BAN: let\'s dive in/into'),
 (r"\blet'?s break (?:this|it) down\b", 'HARD-BAN: let\'s break this down'),
 (r"\bwithout further ado\b", 'HARD-BAN: without further ado'),
 (r"\blet'?s unpack\b", 'HARD-BAN: let\'s unpack'),
 (r"\blet'?s jump (?:in|into)\b", 'HARD-BAN: let\'s jump in'),
 (r"\bbuckle up\b", 'HARD-BAN: buckle up'),
 (r"\bhere'?s the kicker\b", 'HARD-BAN: here\'s the kicker'),
 (r"\bdelve\b|\btapestry\b|\bunleash\b|\brobust\b", 'HARD-BAN: slop vocab'),
 (r"\bgame.?changer\b", 'HARD-BAN: game-changer'),
 (r"\bin today'?s (?:world|day and age)\b", 'HARD-BAN: dated-opener slop'),
 (r"\b(?:evolving|shifting|changing|ever[- ]changing|current|modern|competitive|digital)\s+landscape\b", 'HARD-BAN: landscape-metaphor slop'),
]
# Deliberate choices: (A) hard-ban matching is case-insensitive so sentence-initial
# capitals ("Let's dive in.") still fire. The TELLS below stay case-sensitive on purpose.
# The capital "In" of the trailer-open pattern is load-bearing against false positives.
# (D) restored robust / "in today's world" / landscape-metaphor hard-bans that the source
# prose (humanizer H4, greenlist banned-words) declared but the gate scanner omitted; the
# landscape ban is metaphor-only, so bare literal "landscape" (nature/history/travel) passes.
HARD_BAN = [(re.compile(rx, re.IGNORECASE), name) for rx, name in HARD_BAN]

TELLS = HARD_BAN + [
 (r'\bNot [a-z]+\. [A-Z]', 'not-X-period beat'),
 (r'\. Not [a-z][^.]{0,30}\.', 'trailing "Not Y." beat'),
 (r'\btells you everything\b', 'aphoristic "tells you everything"'),
 (r'\bchanges everything\b', 'aphoristic "changes everything"'),
 (r'\bsays everything about\b', 'aphoristic "says everything"'),
 (r'\bnothing would ever be the same\b|\bnever the same again\b', 'narrator prophecy'),
 (r"\byou'?ll never look at\b|\byou will never look at\b", 'second-person prophecy'),
 (r'\bIn a world\b', 'trailer open'),
 (r'\bThis is the story of\b', 'narrator open'),
 (r'\bwhat happens next\b', 'narrator tease'),
 (r'\bone at a time\b', 'parallel-fall cadence (judge in context)'),
 (r'\bThe rest, as they say\b', 'narrator cliche'),
 (r'\bis the (thermometer|medicine|engine|fuel|currency|architecture) of\b|\bis the \w+\. \w+ is the \w+\.', 'clever written pair'),
 (r"(?i)\b(countless|numerous|myriad|innumerable|a plethora of|vast (?:amounts|majority|swaths)(?: of)?|tons of|huge amounts of)\b", 'vague-quantity hedge (H19: use the real number)'),
]

# Shape candidates need D7 adjudication: regexes cannot tell a contrast from a quantity condition.
ANTITHESIS_PATTERNS = [
 (r"(?i)\b(?:is|was|are|were|do|does|did|has|had)n['’]?t\b[^.!?\n]{2,50}?[.,;]\s*(?:it|that|this)\b(?:['’]s|\s+(?:is|was))\b", "reframe: isn't X, it's Y"),
 (r"(?i)\bnot\s+(?:about|just|only|merely)\b[^.!?\n]{0,50}?[.,;]\s*(?:it['’]?s|it\s+(?:is|was)|that['’]?s|this is|but)\b", "reframe: not just X, it's Y"),
 (r"(?i)\bless\s+\w+[^.!?\n]{0,25},\s*more\s+\w+\b", "reframe: less X, more Y"),
 (r"\bNot [a-z]+\. [A-Z]", "not-X-period beat"),
 (r"\. Not [a-z][^.]{0,30}\.", 'trailing "Not Y." beat'),
 (r'\bis the (thermometer|medicine|engine|fuel|currency|architecture) of\b|\bis the \w+\. \w+ is the \w+\.', "clever written pair"),
]
ANTITHESIS_PATTERNS = [(re.compile(rx), name) for rx, name in ANTITHESIS_PATTERNS]

# ECHO CHECK (H18). Candidates for the document-scale echo tell: the script getting
# stuck on one fact or phrase and re-stating it with nothing new attached. Two detectors:
# (1) a distinctive 4-word phrase appearing 3+ times verbatim, (2) a specific number or dollar
# amount appearing 4+ times. These are flags, not fails; a year
# that anchors a timeline can legitimately repeat, so judge each hit. But a fact echoed five
# times with no new information each time is the H18 tell, cut or advance it.
ECHO_STOP = set(("the a an and or but so of to in on at for from with that this those these it its is was are "
                 "were has had have will would could been being as by he she they we you his her their our not").split())

def echo_check(text):
    from collections import Counter
    grams = Counter()
    numbers = Counter()
    for para in spoken_paras(text):
        words = [w.strip(".,'\"") for w in re.findall(r"[A-Za-z0-9$.,'\"]+", para.lower())]
        words = [w for w in words if w]
        for i in range(len(words) - 3):
            gram = tuple(words[i:i+4])
            if all((w in ECHO_STOP or len(w) < 5) and not any(c.isdigit() for c in w) for w in gram):
                continue
            grams[gram] += 1
        for tok in re.findall(r"\$[\d][\d,.]*|\b\d[\d,.]*\b", para):
            numbers[tok.rstrip('.,')] += 1
    hits, seen = [], []
    for gram, n in grams.most_common():
        if n < 3:
            break
        if any(len(set(gram) & set(g)) >= 3 for g in seen):
            continue
        seen.append(gram)
        hits.append(f"  [echo H18: phrase repeated {n}x] \"{' '.join(gram)}\"")
    for tok, n in numbers.most_common():
        if n >= 4:
            hits.append(f"  [echo H18: fact repeated {n}x] \"{tok}\" (each mention past the second must add something new)")
    return hits

def antithesis_candidates(text):
    """Find candidate shapes, not confirmed rhetorical constructions.
    Overlapping matches across patterns are deduped so one passage = one hit."""
    hits = []
    for para in spoken_paras(text):
        spans = []
        for rx, name in ANTITHESIS_PATTERNS:
            for m in rx.finditer(para):
                if any(m.start() < e and m.end() > s for s, e in spans):
                    continue
                spans.append((m.start(), m.end()))
                ctx = para[max(0, m.start()-30):m.end()+30].replace('\n', ' ')
                hits.append(f"  [antithesis candidate: {name}] ...{ctx}...")
    return hits

EXCLUDED_START = '-#*(>|`['
CHUNK_LINES = 6

def _excluded(line):
    s = line.strip()
    return not s or s[0] in EXCLUDED_START or s.startswith('**')

def _strip_fences(text):
    """Blank out fenced code blocks so their lines are never read as narration."""
    out, fenced = [], False
    for line in text.split('\n'):
        if line.strip().startswith('```'):
            fenced = not fenced
            out.append('')
            continue
        out.append('' if fenced else line)
    return '\n'.join(out)

def _blocks(text):
    return [b for b in re.split(r'\n[ \t]*\n', _strip_fences(text)) if b.strip()]

def line_mode(text):
    """True when the file has no blank-line paragraph breaks but many narration lines."""
    blocks = _blocks(text)
    if len(blocks) != 1:
        return False
    return sum(1 for line in blocks[0].splitlines() if not _excluded(line)) > CHUNK_LINES

def spoken_paras(text):
    """plain paragraphs = likely word-for-word blocks (not bullets/headers/cues/notes).
    Lines that start with a cue, heading, bullet, quote or note marker are dropped, also
    inside a block (a [B-ROLL: ...] line above its narration line); fenced blocks are
    dropped; the remaining lines of each blank-line block are joined into one paragraph."""
    blocks = _blocks(text)
    chunked = line_mode(text)
    for block in blocks:
        lines = [line.strip() for line in block.splitlines() if not _excluded(line)]
        if not lines:
            continue
        if chunked:
            for i in range(0, len(lines), CHUNK_LINES):
                yield ' '.join(lines[i:i+CHUNK_LINES])
        else:
            yield ' '.join(lines)

ENGLISH_MARKERS = set(("the and of to is was that it for with his her they this but he she you are were "
                       "be have had on at by from not what which when there their them its been would could").split())

def looks_english(paragraphs):
    """Share of common English words. Returns (is_english, share, words) for texts of 40+ words."""
    words = re.findall(r"[^\W\d_]+", ' '.join(paragraphs).casefold())
    if len(words) < 40:
        return True, None, len(words)
    share = sum(1 for w in words if w in ENGLISH_MARKERS) / len(words)
    return share >= 0.12, share, len(words)

def short_sents(para):
    sents = [x.strip() for x in re.split(r'(?<=[.!?])\s+', para) if x.strip()]
    shorts = [x for x in sents if len(x.split()) <= 4 and x[-1:] in '.!'
              and not x.lower().startswith(('let', 'so', 'ok', 'okay', 'yeah', 'yes', 'no,', 'go.', 'now,'))]
    return shorts, len(sents)

def scan_text(text):
    if 'SUPERSEDED' in text[:200]:
        return []
    hits = []
    for para in spoken_paras(text):
        # One-codepoint normalization for matching only; quotes and offsets in
        # the reported source passage stay unchanged, and inputs are never edited.
        match_text = para.replace('’', "'").replace('‘', "'")
        for rx, name in TELLS:
            for m in re.finditer(rx, match_text):
                ctx = para[max(0, m.start()-40):m.end()+40].replace('\n', ' ')
                hits.append(f"  [{name}] ...{ctx}...")
        shorts, total = short_sents(para)
        if len(shorts) >= 2:
            head = para[:70].replace(chr(10), ' ')
            hits.append(f"  [staccato x{len(shorts)}/{total}] " + " | ".join(f'"{s}"' for s in shorts[:4]) + f"  << {head}...")
    return hits

def scan(path):
    return scan_text(Path(path).read_text(encoding='utf8'))

def batch_evidence(documents):
    """Report shared phrases and boundary paragraphs. Never decide what to edit."""
    phrases = defaultdict(set)
    rows = []
    for path, text in documents.items():
        paras = list(spoken_paras(text))
        if not paras:
            continue
        rows.append((path, paras[0], paras[-1]))
        for para in paras:
            words = re.findall(r"\b[\w']+\b", para.casefold())
            for i in range(len(words) - 3):
                gram = tuple(words[i:i+4])
                if all(word in ECHO_STOP for word in gram):
                    continue
                phrases[gram].add(path)
    if len(rows) < 2:
        return []
    lines = ["BATCH EVIDENCE: shared phrases and opening/closing paragraphs; judge in context."]
    for path, first, last in rows:
        lines.extend([f"  {path}", f"    OPEN: {first}", f"    CLOSE: {last}"])
    for gram, paths in sorted(phrases.items()):
        if len(paths) >= 2:
            lines.append(f"  [shared phrase in {len(paths)} files] {' '.join(gram)!r}: {', '.join(sorted(paths))}")
    lines.append("Repeated names, quotations, and series conventions are not automatically defects.")
    return lines

def _phrase_rx(phrase):
    body = r'\s+'.join(re.escape(part) for part in phrase.replace('’', "'").split())
    left = r"(?<![\w'])" if re.match(r"[\w']", phrase) else ''
    right = r"(?![\w'])" if re.search(r"[\w']$", phrase) else ''
    return re.compile(left + body + right, re.IGNORECASE)

def phrase_rates(argv):
    """--rate mode: phrase counts per 1,000 narration words. Counts only, never a verdict."""
    if '--' not in argv:
        print('Usage: python3 trailer-voice-scan.py --rate "phrase one" "phrase two" [--words N] -- file1 [file2 ...]')
        return 2
    split = argv.index('--')
    head, targets = argv[:split], argv[split + 1:]
    words_for_script = None
    if '--words' in head:
        i = head.index('--words')
        try:
            words_for_script = int(head[i + 1].replace(',', ''))
            if words_for_script < 1:
                raise ValueError
        except (IndexError, ValueError):
            print("INPUT ERROR: --words needs a positive whole number, for example --words 1300")
            return 2
        head = head[:i] + head[i + 2:]
    phrases = [p for p in head if p.strip()]
    files = sorted(set(f for a in targets for f in (g.glob(a) or [a])))
    if not phrases or not files:
        print('Usage: python3 trailer-voice-scan.py --rate "phrase one" "phrase two" [--words N] -- file1 [file2 ...]')
        return 2
    texts, errors = [], 0
    for f in files:
        try:
            text = Path(f).read_text(encoding='utf8')
        except (OSError, UnicodeError) as e:
            print(f"INPUT ERROR: {f}: {e}")
            errors += 1
            continue
        paras = list(spoken_paras(text))
        n = sum(len(p.split()) for p in paras)
        print(f"FILE: {f}: {n} narration words read")
        texts.append(' '.join(p.replace('’', "'").replace('‘', "'") for p in paras))
    total_words = sum(len(t.split()) for t in texts)
    if not total_words:
        print("NOT RUN: no eligible narration in the files given.")
        return 2
    print(f"PHRASE RATES across {len(texts)} file(s), {total_words} narration words:")
    for phrase in phrases:
        rx = _phrase_rx(phrase)
        count = sum(len(rx.findall(t)) for t in texts)
        rate = count * 1000 / total_words
        line = f"  \"{phrase}\": {count} use(s), {rate:.2f} per 1,000 words"
        if words_for_script:
            ceiling = -(-count * words_for_script // total_words) if count else 0
            line += f"; ceiling for a {words_for_script}-word script: {ceiling}"
        print(line)
    print("A rate is a ceiling for scripts, not a quota. Counts only; judge each use against the anchor (Greenlight D1).")
    return 2 if errors else 0

if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--rate':
        sys.exit(phrase_rates(args[1:]))
    if not args:
        print("Usage: python3 trailer-voice-scan.py your-script.md [more files or globs...]")
        sys.exit(2)
    files = sorted(set(f for a in args for f in (g.glob(a) or [a])))
    total = 0
    antithesis_total = 0
    non_english = 0
    errors = 0
    completed = 0
    documents = {}
    for f in files:
        try:
            text = Path(f).read_text(encoding='utf8')
            superseded = 'SUPERSEDED' in text[:200]
        except (OSError, UnicodeError) as e:
            print(f"INPUT ERROR: {f}: {e}")
            errors += 1
            continue
        print(f"\nFILE: {f}")
        if superseded:
            print("NOT RUN: file is marked SUPERSEDED.")
            continue
        paragraphs = list(spoken_paras(text))
        blocks = _blocks(text)
        unit = "line blocks" if line_mode(text) else "likely-spoken paragraphs"
        print(f"COVERAGE: {len(paragraphs)} {unit}; {len(blocks)} blank-line blocks in file; {sum(len(p) for p in paragraphs)} characters scanned; {sum(len(p.split()) for p in paragraphs)} words.")
        if line_mode(text):
            print(f"NOTE: no blank lines between paragraphs, so the narration was read line by line in blocks of {CHUNK_LINES} lines. Add blank lines between paragraphs for paragraph-level results.")
        print("Excluded headings, bullets, cue lines, fenced/marked blocks and production notes need a separate manual read. Phrase matching is English-oriented.")
        if not paragraphs:
            print("NOT RUN: no eligible narration. Supply plain paragraphs; zero coverage clears nothing.")
            errors += 1
            continue
        english, share, nwords = looks_english(paragraphs)
        if not english:
            non_english += 1
            print(f"LANGUAGE WARNING: this narration does not look like English ({share:.0%} common English words across {nwords} words). The phrase lists below are English-only, so a zero count here proves nothing. Do the machine-ban and shape read by hand in the channel's language (Greenlight D3). Staccato, echo and batch counts still apply.")
        completed += 1
        documents[f] = text
        hits = scan_text(text)
        ahits = antithesis_candidates(text)
        ehits = echo_check(text)
        total += len(hits)
        antithesis_total += len(ahits)
        for h in hits:
            print(h)
        if ahits:
            print(f"  -- ANTITHESIS/REFRAME CANDIDATES: {len(ahits)} hit(s); review before counting in D7")
            for h in ahits:
                print(h)
        if ehits:
            print(f"  -- ECHO CHECK (H18): {len(ehits)} hit(s)")
            for h in ehits:
                print(h)
    for line in batch_evidence(documents):
        print(line)
    print(f"\n{total} candidate flags across {completed} files. {len(files)} requested; {errors} input/coverage errors. Judge each flag by the shape test in the TubeCraft voice-anchoring reference. Enumerations are real speech, leave them alone.")
    if non_english:
        print(f"LANGUAGE WARNING: {non_english} file(s) did not look like English. Their phrase flags (or their absence) are not evidence; read them by hand.")
    print(f"Antithesis/reframe candidates: {antithesis_total} mechanical hit(s). Each must be accepted or rejected with a reason under Greenlight D7. Only confirmed shapes count toward its thresholds; zero hits do not clear a script. Complete the by-eye scan too.")
    sys.exit(2 if errors else 0)
