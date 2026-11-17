
import shutil
import subprocess
from unittest import result


def check_for_update(tool):
    """
    Check whether a newer version is available through WinGet.
    """

    package_id = tool.get("package_id")

    if not package_id:
        return {
            "available": False,
            "message": "No package ID configured."
        }

    try:
        result = subprocess.run(
            [
                "winget",
                "upgrade",
                "--id", package_id,
                "--exact"
            ],
            capture_output=True,
            text=True,
            timeout=60
        )

        output = result.stdout + result.stderr

        if "No available upgrade found" in output or "No newer package versions" in output:
             return {
                 "available": False,
                 "message": "Tool is already up to date."
            }

        if "No applicable upgrade found" in output:
            return {
                 "available": False,
                 "message": "Tool is already up to date."
           }

        if result.returncode == 0:
           return {
                "available": True,
                "message": "Update available. Please review WinGet output."
      }

        return {
    "available": False,
    "message": (
        f"WinGet update check failed.\n"
        f"Exit code: {result.returncode}\n"
        f"Details: {(result.stderr or result.stdout).strip()}"
    )
}

    except (subprocess.TimeoutExpired, OSError) as error:
        return {
            "available": False,
            "message": f"Update check failed: {error}"
        }

def update_tool(tool):
    """
    Upgrade an installed software tool using WinGet.
    """

    package_manager = tool.get("package_manager")
    package_id = tool.get("package_id")

    if package_manager != "winget" or not package_id:
        return {
            "success": False,
            "message": "No supported update method configured."
        }

    if shutil.which("winget") is None:
        return {
            "success": False,
            "message": "WinGet is not available."
        }

    print(f"\nTool: {tool['name']}")
    print(f"Package ID: {package_id}")
    update_status = check_for_update(tool)

    print("\nUpdate Status:", update_status["message"])

    if not update_status["available"]:
        return {
            "success": False,
            "message": update_status["message"]
        }
    confirmation = input("Do you want to check and install updates? (y/n): ")

    if confirmation.strip().lower() != "y":
        return {
            "success": False,
            "message": "Update cancelled by user."
        }

    command = [
        "winget",
        "upgrade",
        "--id", package_id,
        "--exact",
        "--accept-source-agreements",
        "--accept-package-agreements"
    ]

    try:
        result = subprocess.run(command, timeout=1800)

        if result.returncode == 0:
            return {
                "success": True,
                "message": f"{tool['name']} update process completed."
            }

        return {
            "success": False,
            "message": f"Update failed (exit code {result.returncode})."
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "message": "Update process timed out."
        }

    except OSError as error:
        return {
            "success": False,
            "message": f"Could not execute WinGet: {error}"
        }
