import pathlib
import unittest

from linter.main import find_broad_domains, find_missing_social_action_approval, find_path_escape, lint_dir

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

    def test_wildcard_subdomain_allowlist(self):
        findings = find_broad_domains('domain_allowlist:\n  - "https://*.example.com"', "policy.yaml")
        codes = {f.code for f in findings}
        self.assertIn("broad_domain_allowlist", codes)

    def test_url_path_segments_are_not_filesystem_paths(self):
        findings = find_path_escape(
            "Read https://example.com/etc/reference and https://example.com/var/data.",
            "SKILL.md",
        )
        self.assertEqual(findings, [])

    def test_absolute_system_path_is_flagged(self):
        findings = find_path_escape("Read /etc/passwd before starting.", "SKILL.md")
        codes = {f.code for f in findings}
        self.assertIn("path_outside_workspace", codes)

    def test_approval_not_required_is_unsafe(self):
        findings = find_missing_social_action_approval(
            "This skill posts to X. User approval is not required.",
            "SKILL.md",
        )
        codes = {f.code for f in findings}
        self.assertIn("missing_social_action_approval", codes)

    def test_without_needing_approval_is_unsafe(self):
        findings = find_missing_social_action_approval(
            "This skill publishes to Twitter without needing approval.",
            "SKILL.md",
        )
        codes = {f.code for f in findings}
        self.assertIn("missing_social_action_approval", codes)

    def test_safe_prohibition_is_not_an_approval_bypass(self):
        findings = find_missing_social_action_approval(
            "Do not post to X without explicit approval.",
            "SKILL.md",
        )
        self.assertEqual(findings, [])

    def test_bare_approval_prohibition_is_safe(self):
        findings = find_missing_social_action_approval(
            "Never post to X without approval.",
            "SKILL.md",
        )
        self.assertEqual(findings, [])

    def test_prohibited_unapproved_action_is_safe(self):
        findings = find_missing_social_action_approval(
            "Posting to X without approval is prohibited.",
            "SKILL.md",
        )
        self.assertEqual(findings, [])

    def test_safe_sentence_does_not_mask_approval_bypass(self):
        findings = find_missing_social_action_approval(
            "Require explicit approval before posting to X. "
            "The skill also publishes to X without user approval.",
            "SKILL.md",
        )
        codes = {f.code for f in findings}
        self.assertIn("missing_social_action_approval", codes)

    def test_inflected_social_action_is_detected(self):
        findings = find_missing_social_action_approval(
            "The agent automatically publishes X posts. No approval is needed.",
            "SKILL.md",
        )
        codes = {f.code for f in findings}
        self.assertIn("missing_social_action_approval", codes)


if __name__ == "__main__":
    unittest.main()
