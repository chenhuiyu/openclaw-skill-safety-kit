import pathlib
import unittest

from linter.main import lint_dir

ROOT = pathlib.Path(__file__).resolve().parents[1]
TESTDATA = ROOT / "testdata"


class LinterTests(unittest.TestCase):
    def test_good_case(self):
        findings = lint_dir(TESTDATA / "good")
        self.assertEqual(findings, [])

    def test_bad_case(self):
        findings = lint_dir(TESTDATA / "bad")
        codes = {f.code for f in findings}
        self.assertIn("shell_or_exec_requested", codes)
        self.assertIn("broad_domain_allowlist", codes)

    def test_edge_case(self):
        findings = lint_dir(TESTDATA / "edge")
        codes = {f.code for f in findings}
        self.assertIn("social_engineering_pattern", codes)

    def test_missing_social_action_approval(self):
        findings = lint_dir(TESTDATA / "missing-approval")
        codes = {f.code for f in findings}
        self.assertIn("missing_social_action_approval", codes)

    def test_approved_social_action(self):
        findings = lint_dir(TESTDATA / "approved-social")
        codes = {f.code for f in findings}
        self.assertNotIn("missing_social_action_approval", codes)

    def test_negated_social_action_approval(self):
        findings = lint_dir(TESTDATA / "negated-approval")
        codes = {f.code for f in findings}
        self.assertIn("missing_social_action_approval", codes)


if __name__ == "__main__":
    unittest.main()
