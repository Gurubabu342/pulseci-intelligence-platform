import runpy
import unittest
from pathlib import Path

evaluate = runpy.run_path(str(Path(__file__).resolve().parents[1] / "products/pulseci-trust/demo.py"))["evaluate_access"]

class TestTrustDemo(unittest.TestCase):
    def test_permitted_role(self):
        self.assertEqual(evaluate(active=True, mfa=True, role="employee", app="wiki")["decision"], "allow")
    def test_missing_mfa(self):
        self.assertEqual(evaluate(active=True, mfa=False, role="employee", app="wiki")["decision"], "deny")
    def test_inactive(self):
        self.assertEqual(evaluate(active=False, mfa=True, role="admin", app="wiki")["decision"], "deny")
    def test_unknown_role(self):
        self.assertEqual(evaluate(active=True, mfa=True, role="unknown", app="wiki")["decision"], "deny")
    def test_role_mismatch(self):
        self.assertEqual(evaluate(active=True, mfa=True, role="employee", app="admin-console")["decision"], "deny")
    def test_unknown_application(self):
        self.assertEqual(evaluate(active=True, mfa=True, role="admin", app="unknown")["decision"], "deny")
