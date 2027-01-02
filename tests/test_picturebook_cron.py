import json
import importlib.util
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest

spec = importlib.util.spec_from_file_location('cron', Path(__file__).resolve().parents[1] / 'scripts/run_picturebook_cron.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

class GateTests(unittest.TestCase):
    def test_cli_missing_spec_exits_nonzero(self):
        r = subprocess.run([sys.executable, str(Path(m.__file__)), '--verify-only', '--date', '1900-01-01'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn('missing/mismatched news specification', r.stderr)

    def test_no_missing_image_success_even_with_successful_agent(self):
        m.require_success(0, {'status': 'ok'})
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError, 'missing required artifact'):
                m.verify_artifacts(Path(d), ['assets/absent.png'], lambda _: b'')

    def test_tiny_or_non_png_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.png'
            for data in [m.PNG, b'x'*10001]:
                p.write_bytes(data)
                with self.assertRaisesRegex(ValueError, 'invalid or empty PNG'):
                    m.verify_artifacts(Path(d), ['a.png'], lambda _: data)

    def test_remote_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            (Path(d)/'a.png').write_bytes(m.PNG+b'x'*10001)
            with self.assertRaisesRegex(ValueError, 'remote content mismatch'):
                m.verify_artifacts(Path(d), ['a.png'], lambda _: b'old')

    def test_matching_remote_passes(self):
        with tempfile.TemporaryDirectory() as d:
            data=m.PNG+b'x'*10001
            (Path(d)/'a.png').write_bytes(data)
            self.assertEqual(m.verify_artifacts(Path(d), ['a.png'], lambda _: data)[0]['bytes'],len(data))

    def test_agent_timeout_or_failure_never_passes(self):
        for code,status in [(2,'timeout'),(0,'error'),(1,'ok')]:
            with self.assertRaises(ValueError):m.require_success(code, {'status':status})

    def test_recovery_cannot_change_date_or_escape_directory(self):
        for name in ['../x.png','news-digest-2026-12-23.png']:
            with self.assertRaises(ValueError):m.expected_paths('2026-12-22',name)
        self.assertEqual(len(m.expected_paths('2026-12-22')),5)

class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.item = {'path': 'assets/a.png', 'url': m.RAW+'assets/a.png', 'sha256': 'abc'}
        self.row = {'date': '2027-01-02', 'agent': 'lenovo1', 'prompt': 'original\n한국어', 'url': self.item['url'], 'sha256': 'abc'}

    def check(self, rows):
        return m.verify_image_registry('2027-01-02', [self.item], ('\n'.join(json.dumps(r) for r in rows)).encode())

    def test_registered_image_passes(self):
        self.assertEqual(self.check([self.row]), [self.item['url']])

    def test_missing_or_wrong_record_blocks_success(self):
        with self.assertRaises(ValueError): self.check([])
        for field, value in [('date', '2027-01-01'), ('agent', 'other'), ('prompt', ''), ('url', 'wrong'), ('sha256', 'old')]:
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.check([dict(self.row, **{field: value})])

if __name__=='__main__':unittest.main()
