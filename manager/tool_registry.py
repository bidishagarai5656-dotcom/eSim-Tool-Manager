
import json
import platform
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_FILE = PROJECT_ROOT / "config" / "tools.json"


def get_current_platform():
    """Identify the current operating system."""
    system = platform.system().lower()

    if system == "windows":
        return "windows"
    elif system == "linux":
        return "linux"

    return None


def load_tools():
    """Load tool configurations for the current operating system."""
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            configuration = json.load(file)

        current_platform = get_current_platform()

        if current_platform is None:
            print("Error: This operating system is not supported.")
            return []

        tools = []

        for tool in configuration.get("tools", []):
            platform_config = tool.get("platforms", {}).get(
                current_platform
            )

            if platform_config:
                configured_tool = {
                    "name": tool["name"],
                    "category": tool.get("category", "General"),
                    **platform_config
                }
                tools.append(configured_tool)

        return tools

    except FileNotFoundError:
        print("Error: tools.json was not found.")
        return []

    except json.JSONDecodeError:
        print("Error: Invalid JSON configuration.")
        return []

    except KeyError as error:
        print(f"Error: Missing configuration field: {error}")
        return []
