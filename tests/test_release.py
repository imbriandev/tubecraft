"""Check that publication defaults keep user data and local tools untracked."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublishingPrivacy(unittest.TestCase):
    def test_git_allowlist(self):
        with tempfile.TemporaryDirectory() as directory:
            subprocess.run(['git', 'init', '-q', directory], check=True)
            shutil.copyfile(ROOT / '.gitignore', Path(directory) / '.gitignore')
            public = ['.gitignore', 'README.md', 'PLAYBOOK.md', 'AGENTS.md', 'GLOSSARY.md',
                      'docs/skill-migration.json', 'docs/skill-migration.md', 'docs/BACKLOG.md',
                      'tests/test_skills.py', 'tests/test_release.py', 'tests/routing-cases.md',
                      '.github/workflows/checks.yml']
            public += [str(path.relative_to(ROOT)) for path in
                       (ROOT / '.agents/skills').glob('tubecraft*/**/*') if path.is_file()
                       and '__pycache__' not in path.parts]
            private = ['channels/ABC/CHANNEL-PROFILE.md', 'drafts/ABC/script.md',
                       'channels/calm-woodshop/CHANNEL-PROFILE.md',
                       'drafts/calm-woodshop/script.md',
                       'transcripts/reference.txt', '.env', '.env.local', 'credentials.json',
                       '.agents/skills/grilling/SKILL.md',
                       '.agents/skills/writing-for-agents/SKILL.md',
                       '.agents/skills/tubecraft/.env',
                       '.agents/skills/tubecraft/references/private.key',
                       '.agents/skills/tubecraft/node_modules/package/index.js',
                       'tests/__pycache__/test_skills.cpython-313.pyc',
                       'docs/private-notes.md', 'personal-notes.md']
            for paths, ignored in [(public, False), (private, True)]:
                for path in paths:
                    with self.subTest(path=path):
                        result = subprocess.run(
                            ['git', 'check-ignore', '--no-index', '-q', path], cwd=directory)
                        self.assertEqual(result.returncode, 0 if ignored else 1)


if __name__ == '__main__':
    unittest.main()
