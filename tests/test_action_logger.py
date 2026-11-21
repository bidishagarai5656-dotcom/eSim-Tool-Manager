
import unittest
import tempfile
import logging
from pathlib import Path
from unittest.mock import patch

from manager.action_logger import log_action, get_logger


class TestActionLogger(unittest.TestCase):

    def setUp(self):
        self.logger = get_logger()

        for handler in self.logger.handlers[:]:
            handler.close()
            self.logger.removeHandler(handler)

    def tearDown(self):
        for handler in self.logger.handlers[:]:
            handler.close()
            self.logger.removeHandler(handler)

    def test_successful_action_logging(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "actions.log"

            with patch("manager.action_logger.LOG_DIRECTORY", Path(temp_dir)), \
                 patch("manager.action_logger.LOG_FILE", log_file):

                log_action(
                    "INSTALL",
                    "KiCad",
                    "SUCCESS",
                    "Installation completed."
                )

                self.logger = get_logger()

                for handler in self.logger.handlers:
                    handler.flush()

                content = log_file.read_text(encoding="utf-8")

                self.assertIn("INSTALL", content)
                self.assertIn("KiCad", content)
                self.assertIn("SUCCESS", content)

                for handler in self.logger.handlers[:]:
                    handler.close()
                    self.logger.removeHandler(handler)

    def test_failed_action_logging(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = Path(temp_dir) / "actions.log"

            with patch("manager.action_logger.LOG_DIRECTORY", Path(temp_dir)), \
                 patch("manager.action_logger.LOG_FILE", log_file):

                log_action(
                    "UPDATE",
                    "GHDL",
                    "FAILED",
                    "Update failed."
                )

                self.logger = get_logger()

                for handler in self.logger.handlers:
                    handler.flush()

                content = log_file.read_text(encoding="utf-8")

                self.assertIn("UPDATE", content)
                self.assertIn("GHDL", content)
                self.assertIn("FAILED", content)

                for handler in self.logger.handlers[:]:
                    handler.close()
                    self.logger.removeHandler(handler)


if __name__ == "__main__":
    unittest.main()
