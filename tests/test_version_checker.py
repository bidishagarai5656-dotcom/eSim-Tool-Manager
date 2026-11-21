
import os
import unittest
from unittest.mock import patch, Mock

from manager.version_checker import (
    check_tool_version,
    expand_configured_path,
    is_version_compatible
)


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
        mock_run.return_value = Mock(
            returncode=0,
            stdout="git version 2.53.0",
            stderr=""
        )

        result = check_tool_version("git", ["--version"])

        self.assertTrue(result["found"])
        self.assertTrue(result["version_checked"])
        self.assertEqual(result["version"], "git version 2.53.0")

    @patch.dict(os.environ, {"ESIM_TEST_PATH": "C:/Tools/KiCad"})
    def test_windows_environment_variable_expansion(self):
        result = expand_configured_path("%ESIM_TEST_PATH%/bin")
        self.assertEqual(result, "C:/Tools/KiCad/bin")

    @patch.dict(os.environ, {"ESIM_TEST_PATH": "/usr/local/kicad"})
    def test_linux_environment_variable_expansion(self):
        result = expand_configured_path("$ESIM_TEST_PATH/bin")
        self.assertEqual(result, "/usr/local/kicad/bin")

    @patch("manager.version_checker.subprocess.run")
    @patch("manager.version_checker.os.path.isfile", return_value=True)
    @patch("manager.version_checker.shutil.which")
    def test_custom_installation_path(
        self, mock_which, mock_isfile, mock_run
    ):
        mock_run.return_value = Mock(
            returncode=0,
            stdout="git version 2.53.0",
            stderr=""
        )

        result = check_tool_version(
            "git",
            ["--version"],
            "C:/Custom/Git/bin/git.exe"
        )

        self.assertTrue(result["found"])
        self.assertTrue(result["version_checked"])

        mock_run.assert_called_once_with(
            ["C:/Custom/Git/bin/git.exe", "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        mock_which.assert_not_called()

    def test_minimum_version_compatible(self):
        self.assertTrue(
            is_version_compatible("git version 2.53.0", minimum_version="2.50.0")
        )

    def test_minimum_version_incompatible(self):
        self.assertFalse(
            is_version_compatible("git version 2.40.0", minimum_version="2.50.0")
        )

    def test_maximum_version_incompatible(self):
        self.assertFalse(
            is_version_compatible("Python 3.13.0", maximum_version="3.12.0")
        )

    def test_version_boundary_compatible(self):
        self.assertTrue(
            is_version_compatible("Python 3.12.0", minimum_version="3.12")
        )

    def test_invalid_version_requirement(self):
        with self.assertRaises(ValueError):
            is_version_compatible("Git 2.53.0", minimum_version="invalid")


if __name__ == "__main__":
    unittest.main()
