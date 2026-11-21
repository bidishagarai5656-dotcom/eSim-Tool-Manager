
import unittest
from unittest.mock import patch, Mock

from manager.installer import install_tool


class TestInstaller(unittest.TestCase):

    def setUp(self):
        self.tool = {
            "name": "KiCad",
            "executable": "kicad-cli",
            "path": "kicad-cli.exe",
            "version_args": ["version"],
            "package_manager": "winget",
            "package_id": "KiCad.KiCad"
        }

    @patch("manager.installer.shutil.which", return_value="winget")
    @patch("builtins.input", return_value="n")
    def test_install_cancelled(self, mock_input, mock_which):
        result = install_tool(self.tool)

        self.assertFalse(result["success"])
        self.assertFalse(result["verified"])
        self.assertIn("cancelled", result["message"].lower())

    @patch("manager.installer.subprocess.run")
    @patch("manager.installer.check_tool_version")
    @patch("manager.installer.shutil.which", return_value="winget")
    @patch("builtins.input", return_value="y")
    def test_install_success(
        self, mock_input, mock_which, mock_version, mock_run
    ):
        mock_run.return_value = Mock(returncode=0)

        mock_version.return_value = {
            "found": True,
            "version_checked": True,
            "version": "KiCad 10.0.8"
        }

        result = install_tool(self.tool)

        self.assertTrue(result["success"])
        self.assertTrue(result["verified"])
        self.assertIn("verified successfully", result["message"])

    @patch("manager.installer.subprocess.run")
    @patch("manager.installer.check_tool_version")
    @patch("manager.installer.shutil.which", return_value="/usr/bin/apt")
    @patch("builtins.input", return_value="y")
    def test_apt_install_success(
        self, mock_input, mock_which, mock_version, mock_run
    ):
        linux_tool = {
            "name": "KiCad",
            "executable": "kicad-cli",
            "version_args": ["version"],
            "package_manager": "apt",
            "package_id": "kicad"
        }

        mock_run.return_value = Mock(returncode=0)

        mock_version.return_value = {
            "found": True,
            "version_checked": True,
            "version": "KiCad 10.0.8"
        }

        result = install_tool(linux_tool)

        self.assertTrue(result["success"])
        self.assertTrue(result["verified"])

        mock_run.assert_called_once_with(
            ["sudo", "apt-get", "install", "-y", "kicad"],
            timeout=1800
        )

    @patch("manager.installer.shutil.which", return_value="/usr/bin/apt")
    @patch("builtins.input", return_value="n")
    def test_apt_install_cancelled(self, mock_input, mock_which):
        linux_tool = {
            "name": "Git",
            "executable": "git",
            "version_args": ["--version"],
            "package_manager": "apt",
            "package_id": "git"
        }

        result = install_tool(linux_tool)

        self.assertFalse(result["success"])
        self.assertFalse(result["verified"])
        self.assertIn("cancelled", result["message"].lower())


if __name__ == "__main__":
    unittest.main()
