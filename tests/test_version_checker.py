
import unittest
from unittest.mock import patch

from manager.version_checker import check_tool_version


class TestVersionChecker(unittest.TestCase):

    @patch("manager.version_checker.shutil.which")
    def test_tool_not_found(self, mock_which):
        mock_which.return_value = None

        result = check_tool_version("unknown_tool", ["--version"])

        self.assertFalse(result["found"])
        self.assertFalse(result["version_checked"])

    @patch("manager.version_checker.subprocess.run")
    @patch("manager.version_checker.shutil.which")
    def test_version_detected(self, mock_which, mock_run):
        mock_which.return_value = "git"

        mock_run.return_value.returncode = 0
        mock_run.return_value.stdout = "git version 2.53.0"
        mock_run.return_value.stderr = ""

        result = check_tool_version("git", ["--version"])

        self.assertTrue(result["found"])
        self.assertTrue(result["version_checked"])
        self.assertEqual(result["version"], "git version 2.53.0")


if __name__ == "__main__":
    unittest.main()
