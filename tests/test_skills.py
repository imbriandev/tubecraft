"""Offline packaging, reference-integrity, and scanner regression checks.

These checks do not run an LLM or prove native skill discovery/script quality.
"""
import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / '.agents/skills'
MANIFEST = json.loads((ROOT / 'docs/skill-migration.json').read_text())
SCANNER = SKILLS / 'tubecraft-humanizer/scripts/trailer-voice-scan.py'
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('voice_scan', SCANNER)
scanner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(scanner)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class SkillPackaging(unittest.TestCase):
    def test_portable_metadata_and_small_entrypoints(self):
        entries = sorted(SKILLS.glob('tubecraft*/SKILL.md'))
        self.assertEqual(len(entries), 11)
        descriptions = []
        for path in entries:
            with self.subTest(path=path):
                text = path.read_text()
                match = re.match(r'---\nname: ([a-z0-9-]+)\ndescription: "([^\n]+)"\n---\n', text)
                self.assertIsNotNone(match)
                self.assertEqual(match[1], path.parent.name)
                self.assertLessEqual(len(match[1]), 64)
                self.assertLessEqual(len(match[2]), 1024)
                self.assertLess(len(text.splitlines()), 100)
                self.assertIn('scope-and-authority.md', text)
                descriptions.append(match[2])
        self.assertEqual(len(descriptions), len(set(descriptions)))

    def test_local_links_and_code_path_pointers_resolve(self):
        paths = list(SKILLS.glob('tubecraft*/**/*.md'))
        paths += [ROOT / 'README.md', ROOT / 'AGENTS.md', ROOT / 'PLAYBOOK.md', ROOT / 'docs/BACKLOG.md']
        for path in paths:
            text = path.read_text()
            links = re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', text)
            # Method references also use inline-code library paths.
            links += re.findall(r'`((?:\.\.?/)[^`\s]+\.(?:md|py))`', text)
            for link in links:
                if re.match(r'^(?:https?://|mailto:|#)', link):
                    continue
                target = unquote(link.split('#', 1)[0])
                with self.subTest(path=path, target=target):
                    self.assertTrue((path.parent / target).is_file())
                    boundary = SKILLS if path.is_relative_to(SKILLS) else ROOT
                    self.assertTrue((path.parent / target).resolve().is_relative_to(boundary))

    def test_active_brand_and_no_orphan_references(self):
        linked = set()
        for path in SKILLS.glob('tubecraft*/**/*'):
            if not path.is_file():
                continue
            text = path.read_text()
            self.assertNotRegex(text, r'FacelessOS|FACELESSOS|faceless-scripts-os-master')
            for link in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', text):
                if not re.match(r'^(?:https?://|mailto:|#)', link):
                    linked.add((path.parent / unquote(link.split('#', 1)[0])).resolve())
        for path in SKILLS.glob('tubecraft*/**/*.md'):
            if path.name != 'SKILL.md':
                self.assertIn(path.resolve(), linked, f'No discovery pointer: {path}')

    def test_reference_content_receipts(self):
        records = MANIFEST['files']
        self.assertEqual(len(records), 46)
        self.assertEqual(len({record['path'] for record in records}), len(records))
        for record in records:
            path = ROOT / record['path']
            with self.subTest(path=path):
                self.assertTrue(path.resolve().is_relative_to(SKILLS))
                self.assertEqual(sha(path), record['sha256'], 'Reference baseline changed')

    def test_key_scoped_contracts(self):
        authority = (SKILLS / 'tubecraft/references/scope-and-authority.md').read_text()
        fiction = (SKILLS / 'tubecraft/references/fiction.md').read_text()
        review = (SKILLS / 'tubecraft-greenlight/references/greenlight.md').read_text()
        self.assertIn('60–90-second cadence', authority)
        self.assertIn('natural variation allowed', review)
        self.assertNotIn('rehook every 30-45 seconds', review)
        self.assertIn('profile identifies it as a Fiction channel', fiction)
        self.assertIn('STORY CANON', fiction)
        self.assertIn('N/A', fiction)
        self.assertIn('not a new fiction pass gate', fiction)
        self.assertIn('Joey Sergio', (SKILLS / 'tubecraft/references/rotation.md').read_text())

    def test_shape_candidates_are_not_a_required_minimum(self):
        review = (SKILLS / 'tubecraft-greenlight/references/greenlight.md').read_text()
        humanizer = (SKILLS / 'tubecraft-humanizer/references/humanizer.md').read_text()
        self.assertIn('Only confirmed entries count toward the thresholds', review)
        self.assertIn('rejected with a reason', review)
        self.assertIn('With less than 10 volts, more than 2 amps', review)
        self.assertNotIn('a D7 ledger with fewer lines than the floor is wrong', review)
        self.assertNotIn('never let the audit report fewer', humanizer)
        self.assertIn('at most 2 antithesis constructions per script', review)

    def test_rotation_is_not_limited_by_bank_size(self):
        rotation = (SKILLS / 'tubecraft/references/rotation.md').read_text()
        self.assertIn('label a fresh move `original`', rotation)
        self.assertIn('Long-form may reuse an ID in non-adjacent sections', rotation)
        self.assertIn('wording and the evidence/story beat are new', rotation)
        self.assertNotIn('Never repeat the same rehook number within a script', rotation)
        self.assertNotIn('must avoid those exact numbers', rotation)
        self.assertNotIn('Pick 2-3 per script', rotation)

    def test_clean_tts_does_not_select_vidrush(self):
        modes = (SKILLS / 'tubecraft/references/output-modes.md').read_text()
        self.assertNotIn('- "clean TTS prose"', modes)
        self.assertIn('explicit request or the approved channel default', modes)
        self.assertIn('does not select Vidrush or import its restrictions', modes)
        self.assertIn('- "for Vidrush"', modes)
        self.assertIn('Default to Traditional only when neither specifies a mode', modes)

    def test_perspective_shift_depends_on_the_approved_promise(self):
        review = (SKILLS / 'tubecraft-greenlight/references/greenlight.md').read_text()
        c4 = review.split('**C4.', 1)[1].split('- [ ] **C5.', 1)[0]
        self.assertIn('only when the approved premise promises to overturn a belief', c4)
        self.assertIn('mark C4 N/A', c4)
        self.assertIn('neutral comparisons', c4)
        self.assertIn('fiction without that promise', c4)
        self.assertIn('all four beats present and in that order', c4)

    def test_profile_template_pointers_survive_relocation(self):
        template = (SKILLS / 'tubecraft-channel-setup/assets/channel-profile-template.md').read_text()
        self.assertIn('## Spoken voice anchor', template)
        pointers = re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', template)
        pointers += re.findall(r'`((?:\.\.?/)[^`\s]+\.(?:md|py))`', template)
        for destination in [ROOT / 'channels/HST/CHANNEL-PROFILE.md', ROOT / 'CHANNEL-HST.md',
                            ROOT / 'channels/calm-woodshop/CHANNEL-PROFILE.md',
                            ROOT / 'CHANNEL-calm-woodshop.md']:
            for pointer in pointers:
                if re.match(r'^(?:https?://|mailto:|#)', pointer):
                    continue
                with self.subTest(destination=destination, pointer=pointer):
                    self.assertTrue((destination.parent / unquote(pointer.split('#', 1)[0])).is_file())

    def test_mode_scan_is_required_and_shared(self):
        entry = (SKILLS / 'tubecraft-greenlight/SKILL.md').read_text()
        review = (SKILLS / 'tubecraft-greenlight/references/greenlight.md').read_text()
        summary = (SKILLS / 'tubecraft/references/quality-and-finish.md').read_text()
        self.assertIn('plus the [output-mode scan](references/greenlight.md#output-mode-scan)', entry)
        mode_scan = review.split('\n## Output-mode scan\n', 1)[1].split('\n## Verdict block', 1)[0]
        for branch in ['Traditional editor-ready', 'Vidrush', 'Narration-only', 'PARTIAL REVIEW']:
            self.assertIn(branch, mode_scan)
        self.assertIn('visual-scripting.md', mode_scan)
        self.assertIn('vidrush.md', mode_scan)
        self.assertIn('output-modes.md', mode_scan)
        self.assertIn('- Mode:', review)
        self.assertIn('greenlight.md#output-mode-scan', summary)
        self.assertNotIn('Fold in the mode scan', summary)

    def test_title_policy_is_shared_by_research_and_packaging(self):
        titles = (SKILLS / 'tubecraft/references/title-formulas.md').read_text()
        for rule in ['50–70 characters', 'not a hard limit', 'spaces and punctuation',
                     'explain the exception', 'at least 2 different framework families']:
            self.assertIn(rule, titles)
        for relative in ['tubecraft-research/SKILL.md', 'tubecraft-research/references/research.md',
                         'tubecraft-packaging/SKILL.md', 'tubecraft-packaging/references/packaging.md',
                         'tubecraft/references/fiction.md']:
            with self.subTest(path=relative):
                self.assertIn('title-formulas.md', (SKILLS / relative).read_text())
        self.assertIn('title-only work may remain provisional', titles)
        packaging = (SKILLS / 'tubecraft-packaging/references/packaging.md').read_text()
        self.assertIn('already selected, fitting title needs no new selection round', packaging)
        for path in SKILLS.glob('tubecraft*/**/*.md'):
            self.assertNotRegex(path.read_text(), r'(?i)under[- ]60 characters', str(path))

    def test_creative_approval_policy_preserves_boundaries(self):
        authority = (SKILLS / 'tubecraft/references/scope-and-authority.md').read_text()
        for rule in ['explicit request, then the approved channel profile', 'Outline only',
                     'Manual choices', 'absent or unknown', 'stricter saved approval requirements',
                     'Review-only requests report', 'material premise or payoff change',
                     'not authorize file writes', 'Human review evidence']:
            self.assertIn(rule, authority)
        self.assertIn('Show the outline and obtain approval before full drafting', authority)
        self.assertIn('Ask before creating, saving, appending, or overwriting user files', authority)
        review = (SKILLS / 'tubecraft-greenlight/references/greenlight.md').read_text()
        self.assertIn('with none of those it scores 0', review)

    def test_creative_policy_callers_do_not_force_old_selection_gates(self):
        paths = ['tubecraft/references/workflow-agreement.md', 'tubecraft-research/SKILL.md',
                 'tubecraft-research/references/research.md', 'tubecraft-brainstorm/SKILL.md',
                 'tubecraft-brainstorm/references/audience-and-brainstorm.md',
                 'tubecraft-packaging/SKILL.md', 'tubecraft-packaging/references/packaging.md',
                 'tubecraft/references/fiction.md']
        for relative in paths:
            text = (SKILLS / relative).read_text()
            with self.subTest(path=relative):
                self.assertIn('scope-and-authority.md#user-control', text)
                for obsolete in ['Never recommend a topic', 'Do not recommend one.',
                                 'Explain options without recommending a winner.',
                                 'The user selects; only then', 'The user picks.']:
                    self.assertNotIn(obsolete, text)
        for relative in ['tubecraft/SKILL.md', 'tubecraft-greenlight/SKILL.md',
                         'tubecraft-humanizer/SKILL.md', 'tubecraft-greenlight/references/greenlight.md']:
            text = (SKILLS / relative).read_text()
            self.assertNotIn('Apply only user-approved fixes', text)
            self.assertNotIn('writer applies the fixes the user OKs', text)

    def test_setup_retains_creative_and_vidrush_defaults(self):
        template = (SKILLS / 'tubecraft-channel-setup/assets/channel-profile-template.md').read_text()
        self.assertIn('Creative approvals: Outline only (default) / Manual choices', template)
        self.assertIn('Vidrush model (when used):', template)
        setup = (SKILLS / 'tubecraft-channel-setup/references/channel-setup.md').read_text()
        self.assertIn('scope-and-authority.md#user-control', setup)
        playbook = (ROOT / 'PLAYBOOK.md').read_text()
        self.assertIn('Viết script cho FIN về lãi kép.', playbook)
        self.assertIn('Manual choices', playbook)

    def test_documented_channel_slug_contract(self):
        setup = (SKILLS / 'tubecraft-channel-setup/references/channel-setup.md').read_text()
        rules = setup.split('### Channel codes and paths\n', 1)[1].split('\n## Step 2.', 1)[0]
        pattern = re.search(r'matching `([^`]+)`', rules)[1]
        self.assertIn('1–63 ASCII characters', rules)

        def valid_slug(code):
            return 1 <= len(code) <= 63 and re.fullmatch(pattern, code) is not None

        for code in ['a', 'hist', 'calm-woodshop', 'channel-2026', 'a' * 63]:
            with self.subTest(code=code):
                self.assertTrue(valid_slug(code))
        for code in ['', 'a' * 64, '-channel', 'channel-', 'calm--woodshop', 'calm woodshop',
                     'Calm-Woodshop', 'calm_woodshop', '.', '..', '../channel',
                     '/tmp/channel', 'channel/other', 'channel\\other', 'kênh',
                     'channel\n', 'channel\x00']:
            with self.subTest(code=code):
                self.assertFalse(valid_slug(code))
        self.assertIn('2–4 ASCII letters such as `MNS`, `FIN`, or `hist` remain valid', rules)
        for boundary in ['Preserve their exact spelling and case',
                         'Never lowercase, rename, or migrate an existing channel automatically',
                         'obtain confirmation before using it',
                         "inside the user's project-root `channels/` directory",
                         'including when symlinks are present', 'case-only collisions',
                         'CHANNEL-calm-woodshop.md', 'does not need to be shortened']:
            self.assertIn(boundary, rules)

    def test_channel_slug_guidance_is_consistent(self):
        entry = (SKILLS / 'tubecraft-channel-setup/SKILL.md').read_text()
        self.assertIn('channel-setup.md#channel-codes-and-paths', entry)
        for path in [SKILLS / 'tubecraft-channel-setup/references/channel-setup.md',
                     SKILLS / 'tubecraft-channel-setup/assets/channel-profile-template.md',
                     ROOT / 'PLAYBOOK.md', ROOT / 'README.md']:
            with self.subTest(path=path):
                text = path.read_text()
                self.assertIn('calm-woodshop', text)
                self.assertIn('1–63', text)
                self.assertNotRegex(text, r'2[-–]4[- ]letter code|Code \(2-4 letters')
        playbook = (ROOT / 'PLAYBOOK.md').read_text()
        for example in ['Channel code: midnight-stories', 'channels/midnight-stories/',
                        'CHANNEL-midnight-stories.md', 'new video on midnight-stories',
                        'for midnight-stories using TubeCraft']:
            self.assertIn(example, playbook)

    def test_long_form_preserves_emotional_arc_not_joke_quota(self):
        long_form = (SKILLS / 'tubecraft/references/long-form.md').read_text()
        for obsolete in ['Maintain the same voice, tone, and energy as the hook',
                         "What's the energy level? Match it.", 'Maintain humor/seriousness ratio',
                         "Section 4 shouldn't have zero"]:
            self.assertNotIn(obsolete, long_form)
        self.assertIn('approved emotional beat', long_form)
        self.assertIn('TRAGEDY, INEVITABILITY', long_form)
        self.assertIn('spoken register', long_form)


class ScannerRegression(unittest.TestCase):
    def test_hard_bans_and_literal_landscape(self):
        hits = scanner.scan_text('Let’s dive in. We measured the digital landscape today.')
        self.assertTrue(any('HARD-BAN' in hit for hit in hits))
        self.assertTrue(any('landscape-metaphor' in hit for hit in hits))
        self.assertFalse(any('HARD-BAN' in hit for hit in scanner.scan_text(
            'We crossed the rocky landscape before the sun came up.')))

    def test_narration_coverage_and_line_chunks(self):
        text = '# Heading\n\n[VISUAL: cue]\nThe latch held the door shut.\n\n```text\nLet us ignore this.\n```\n\n- a note'
        self.assertEqual(list(scanner.spoken_paras(text)), ['The latch held the door shut.'])
        text = '\n'.join(f'The narrator reads line {n}.' for n in range(7))
        self.assertTrue(scanner.line_mode(text))
        self.assertEqual(len(list(scanner.spoken_paras(text))), 2)

    def test_antithesis_echo_and_batch_remain_evidence(self):
        self.assertGreaterEqual(len(scanner.antithesis_candidates("It wasn't luck, it was planning.")), 1)
        repeated = '\n\n'.join(['The warehouse lost $400,000 during the flood.'] * 4)
        self.assertTrue(scanner.echo_check(repeated))
        evidence = scanner.batch_evidence({'a': repeated, 'b': repeated})
        self.assertTrue(any('Repeated names' in line for line in evidence))

    def test_antithesis_false_positives_are_candidates_not_a_floor(self):
        samples = [
            "It wasn't luck, it was planning.",
            'With less than 10 volts, more than 2 amps can flow through this wire.',
            'The batch passed. Not all samples were tested.',
        ]
        for sample in samples:
            with self.subTest(sample=sample):
                hits = scanner.antithesis_candidates(sample)
                self.assertEqual(len(hits), 1)
                self.assertIn('[antithesis candidate:', hits[0])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'script.md'
            path.write_text(samples[1])
            output = subprocess.run([sys.executable, str(SCANNER), str(path)], capture_output=True, text=True)
            self.assertEqual(output.returncode, 0)
            self.assertIn('ANTITHESIS/REFRAME CANDIDATES: 1', output.stdout)
            self.assertIn('accepted or rejected with a reason', output.stdout)
            self.assertNotIn('MINIMUM', output.stdout)
            self.assertNotIn('FLOOR', output.stdout)

    def test_cli_errors_coverage_and_flags(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'script.md'
            missing = subprocess.run([sys.executable, str(SCANNER), str(path)], capture_output=True, text=True)
            self.assertEqual(missing.returncode, 2)
            path.write_text('# Heading\n\n[VISUAL: cue]\n')
            empty = subprocess.run([sys.executable, str(SCANNER), str(path)], capture_output=True, text=True)
            self.assertEqual(empty.returncode, 2)
            self.assertIn('zero coverage clears nothing', empty.stdout)
            path.write_text("Let's dive in. The clerk opened the door before the alarm sounded.")
            flagged = subprocess.run([sys.executable, str(SCANNER), str(path)], capture_output=True, text=True)
            self.assertEqual(flagged.returncode, 0, 'Style flags are not CLI failures')
            self.assertIn('HARD-BAN', flagged.stdout)
            self.assertIn('COVERAGE:', flagged.stdout)

    def test_phrase_rate_script_length_must_be_positive(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'transcript.md'
            path.write_text('Now, she counted the crates.')
            for words in ['-1', '0', '1', '1,000', 'not-a-number', None]:
                args = ['--rate', 'Now,', '--words']
                if words is not None:
                    args.append(words)
                args += ['--', str(path)]
                with self.subTest(words=words):
                    result = subprocess.run([sys.executable, str(SCANNER), *args],
                                            capture_output=True, text=True)
                    if words in ['1', '1,000']:
                        self.assertEqual(result.returncode, 0)
                        length = int(words.replace(',', ''))
                        self.assertIn(f'ceiling for a {length}-word script:', result.stdout)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertIn('positive whole number', result.stdout)
                        self.assertNotIn('PHRASE RATES', result.stdout)

    def test_phrase_rates_and_non_english_warning(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'transcript.md'
            path.write_text('Now, the clerk opened the door. Now, she counted the crates.')
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = scanner.phrase_rates(['Now,', '--words', '100', '--', str(path)])
            self.assertEqual(result, 0)
            self.assertIn('2 use(s)', output.getvalue())
            self.assertIn('not a quota', output.getvalue())
        english, _, _ = scanner.looks_english(['Người kể chuyện bước qua khu rừng trong buổi chiều yên tĩnh. ' * 8])
        self.assertFalse(english)


if __name__ == '__main__':
    unittest.main()
