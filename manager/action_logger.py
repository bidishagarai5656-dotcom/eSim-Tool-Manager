
import logging
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
LOG_DIRECTORY = PROJECT_ROOT / "logs"
LOG_FILE = LOG_DIRECTORY / "actions.log"


def get_logger():
    """Create and return the application logger."""

    LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("esim_tool_manager")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler(
            LOG_FILE,
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


def log_action(action, tool_name, status, message):
    """Save an application action to the log file."""

    logger = get_logger()

    log_message = (
        f"Action: {action} | "
        f"Tool: {tool_name} | "
        f"Status: {status} | "
        f"Details: {message}"
    )

    if status.lower() in ("failed", "error"):
        logger.error(log_message)
    else:
        logger.info(log_message)
