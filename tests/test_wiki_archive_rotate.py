import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
NAMES = ['frameworks-overview', 'models-overview', 'research-overview', 'tools-overview', 'industry-trends']

class ArchiveLinks(unittest.TestCase):
    def test_rotation_preserves_internal_targets_and_fragment(self):
        with tempfile.TemporaryDirectory() as temp:
            root = pathlib.Path(temp)
            (root / 'scripts').mkdir()
            wiki = root / 'context/wiki'
            (wiki / 'archive').mkdir(parents=True)
            (root / 'context/records').mkdir()
            (root / 'context/records/example.md').write_text('source')
            for name in NAMES:
                (wiki / (name + '.md')).write_text(
                    '# Wiki\n## 2026년 1월 1차\n'
                    '[old](archive/' + name + '-archive.md#old)\n'
                    '[record](../records/example.md)\n'
                    '[peer](models-overview.md)\n'
                    '## 2026년 2월 2차\ncurrent\n')
            shutil.copy2(ROOT / 'scripts/wiki_archive_rotate.py', root / 'scripts/wiki_archive_rotate.py')
            subprocess.run([sys.executable, str(root / 'scripts/wiki_archive_rotate.py'), '1'], check=True, capture_output=True)
            for name in NAMES:
                content = (wiki / 'archive' / (name + '-archive.md')).read_text()
                self.assertIn('](' + name + '-archive.md#old)', content)
                self.assertIn('](../../records/example.md)', content)
                self.assertIn('](../models-overview.md)', content)
                self.assertNotIn('](archive/', content)
                self.assertIn('current', (wiki / (name + '.md')).read_text())
                self.assertNotIn('1월 1차', (wiki / (name + '.md')).read_text())

if __name__ == '__main__':
    unittest.main()
