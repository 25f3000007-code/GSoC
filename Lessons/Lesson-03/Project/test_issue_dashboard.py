import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import IssueDashboard


class IssueDashboardTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.issue_file = Path(self.temp_directory.name) / "issue.txt"

    def tearDown(self):
        self.temp_directory.cleanup()

    def test_read_missing_file(self):
        with patch.object(IssueDashboard, "ISSUE_FILE", self.issue_file):
            self.assertEqual(
                IssueDashboard.read_issues(),
                "There is no log file yet",
            )

    def test_add_issue_creates_and_appends_file(self):
        with patch.object(IssueDashboard, "ISSUE_FILE", self.issue_file):
            self.assertEqual(
                IssueDashboard.add_issue("  Login bug  "),
                "Issue added successfully",
            )
            self.assertEqual(
                self.issue_file.read_text(encoding="utf-8"),
                "Login bug\n",
            )

    def test_empty_issue_is_rejected(self):
        with patch.object(IssueDashboard, "ISSUE_FILE", self.issue_file):
            self.assertEqual(
                IssueDashboard.add_issue("   "),
                "Issue cannot be empty",
            )
            self.assertFalse(self.issue_file.exists())

    def test_invalid_menu_input(self):
        with patch("builtins.input", return_value="not-a-number"):
            self.assertIsNone(IssueDashboard.get_menu_choice())


if __name__ == "__main__":
    unittest.main()
