import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

p = Path(__file__).resolve().parents[1] / 'scripts/generate_picturebook.py'
spec = importlib.util.spec_from_file_location('picturebook', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class ReferenceContract(unittest.TestCase):
    def test_real_digest_and_briefing_both_attach_reference_and_guide(self):
        for prefix in ('news-digest', 'briefing'):
            r = m.prepare(m.ROOT, '기업 로봇이 주인공인 장면', f'assets/{prefix}-2099-01-01.png')
            self.assertEqual(r['command'][r['command'].index('--image') + 1], r['reference'])
            self.assertEqual(r['command'][-1], '-')
            self.assertIn('referenced_image_paths', r['prompt'])
            self.assertIn('행동 연출', r['prompt'])
            self.assertIn('not invented branded robot protagonists', r['prompt'])
            self.assertIn('No visual/OCR/QC', r['prompt'])
            self.assertEqual(len(r['reference_sha256']), 64)
    def test_generation_wait_budget_reaches_subprocess(self):
        for extra, expected in (([], 1800), (['--timeout', '2400'], 2400)):
            with tempfile.TemporaryDirectory() as d:
                root = Path(d)
                scene = root / 'scene.md'; scene.write_text('scene')
                output = root / 'result.png'
                request = {'output': str(output), 'command': ['fake'], 'prompt': 'test'}
                def finish(*args, **kwargs):
                    output.write_bytes(b'\x89PNG\r\n\x1a\n' + b'x' * 10000)
                    return SimpleNamespace(returncode=0)
                argv = ['picturebook', '--scene', str(scene), '--output', 'assets/test.png',
                        '--request', str(root / 'request.json')] + extra
                with patch('sys.argv', argv), patch.object(m, 'prepare', return_value=request), \
                     patch.object(m.subprocess, 'run', side_effect=finish) as run:
                    m.main()
                    self.assertEqual(run.call_args.kwargs['timeout'], expected)

    def test_missing_reference_fails_before_launch(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError, 'reference PNG'):
                m.prepare(Path(d), 'news', 'assets/test.png')
    def test_invalid_reference_fails_before_launch(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d); ref = root / m.REFERENCE
            ref.parent.mkdir(parents=True); ref.write_text('not an image')
            with self.assertRaisesRegex(ValueError, 'reference PNG'):
                m.prepare(root, 'news', 'assets/test.png')
    def test_output_cannot_escape_assets(self):
        with self.assertRaisesRegex(ValueError, 'Output'):
            m.prepare(m.ROOT, 'news', '../other.png')

if __name__ == '__main__': unittest.main()
