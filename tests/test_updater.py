
import unittest
from unittest.mock import patch, Mock

from manager.updater import check_for_update, update_tool


class TestUpdater(unittest.TestCase):

    def setUp(self):
        self.tool = {
            "name": "KiCad",
            "executable": "kicad-cli",
            "version_args": ["version"],
            "path": "C:/Tools/KiCad/kicad-cli.exe",
            "package_manager": "winget",
            "package_id": "KiCad.KiCad"
        }

    @patch("manager.updater.shutil.which", return_value="winget")
    @patch("manager.updater.subprocess.run")
    def test_no_update_available(self, mock_run, mock_which):

        mock_run.side_effect = [
            Mock(
                returncode=0,
                stdout="Name  Id          Version\nKiCad KiCad.KiCad 10.0.8",
                stderr=""
            ),
            Mock(
                returncode=0,
                stdout="No applicable upgrade found.",
                stderr=""
            )
        ]

        result = check_for_update(self.tool)

        self.assertFalse(result["available"])
        self.assertEqual(
            result["message"],
            "WinGet recognises the installed package, but no update is currently available."
        )

    @patch("manager.updater.shutil.which", return_value="winget")
    @patch("manager.updater.subprocess.run")
    def test_update_available(self, mock_run, mock_which):

        mock_run.side_effect = [
            Mock(
                returncode=0,
                stdout="Name  Id          Version\nKiCad KiCad.KiCad 10.0.8",
                stderr=""
            ),
            Mock(
                returncode=0,
                stdout=(
                    "Name  Id          Version  Available\n"
                    "KiCad KiCad.KiCad 10.0.8   10.0.9"
                ),
                stderr=""
            )
        ]

        result = check_for_update(self.tool)

        self.assertTrue(result["available"])
        self.assertEqual(
            result["message"],
            "An update is available."
        )

    @patch("manager.updater.shutil.which", return_value="winget")
    @patch("manager.updater.subprocess.run")
    def test_package_not_recognised(self, mock_run, mock_which):

        mock_run.return_value = Mock(
            returncode=0,
            stdout="No installed package found matching input criteria.",
            stderr=""
        )

        result = check_for_update(self.tool)

        self.assertFalse(result["available"])
        self.assertIn(
            "does not recognise",
            result["message"]
        )

    @patch("manager.updater.shutil.which", return_value="winget")
    @patch("manager.updater.check_for_update")
    def test_update_cancelled(self, mock_check, mock_which):

        mock_check.return_value = {
            "available": True,
            "message": "An update is available."
        }

        with patch("builtins.input", return_value="n"):
            result = update_tool(self.tool)

        self.assertFalse(result["success"])
        self.assertEqual(
            result["message"],
            "Update cancelled by user."
        )


if __name__ == "__main__":
    unittest.main()
