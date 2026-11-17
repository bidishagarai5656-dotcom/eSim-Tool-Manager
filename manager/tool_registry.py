
import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "tools.json"


def load_tools():
    """Load supported software tools from the JSON configuration."""

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            configuration = json.load(file)

        return configuration.get("tools", [])

    except FileNotFoundError:
        print("Error: tools.json was not found.")
        return []

    except json.JSONDecodeError:
        print("Error: Invalid JSON configuration.")
        return []
