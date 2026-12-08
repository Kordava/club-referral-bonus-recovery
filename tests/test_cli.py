"""Verify club-referral-bonus-recovery through the installed command."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


class CommandTests(unittest.TestCase):
    """Compare command results with independently specified cases."""

    def test_examples(self):
        """Check valid outputs and diagnostic failures through JSON and process status."""
        cases = [('failure and recovery', {'member': 'm-7', 'invited': True, 'attempts': [{'mark_available': False}, {'mark_available': True}, {'mark_available': True}]}, {'member': 'm-7', 'free_lessons': 1, 'used_mark': True, 'journal': [{'attempt': 1, 'steps': ['grant', 'mark_failed', 'compensate'], 'balance': 0, 'marked': False}, {'attempt': 2, 'steps': ['grant', 'marked'], 'balance': 1, 'marked': True}, {'attempt': 3, 'steps': ['already_used'], 'balance': 1, 'marked': True}]}, None), ('compensation only', {'member': 'm-7', 'invited': True, 'attempts': [{'mark_available': False}]}, {'member': 'm-7', 'free_lessons': 0, 'used_mark': False, 'journal': [{'attempt': 1, 'steps': ['grant', 'mark_failed', 'compensate'], 'balance': 0, 'marked': False}]}, None), ('no referral', {'member': 'm-7', 'invited': False, 'attempts': [{'mark_available': False}, {'mark_available': True}, {'mark_available': True}]}, None, 'a referral is required')]
        with tempfile.TemporaryDirectory() as work:
            scenario = Path(work) / "scenario.json"
            for name, payload, expected, diagnostic in cases:
                with self.subTest(case=name):
                    scenario.write_text(json.dumps(payload), encoding="utf-8")
                    result = subprocess.run(["club-referral-bonus-recovery", scenario], capture_output=True,
                                            text=True, timeout=8)
                    if diagnostic is None:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(json.loads(result.stdout), expected)
                    else:
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, "")
                        self.assertIn(diagnostic, result.stderr)
