
import shutil
import subprocess

from manager.version_checker import check_tool_version


def package_exists_in_output(output, package_id):
    """Check whether the exact package ID appears in WinGet output."""

    for line in output.splitlines():
        fields = line.split()

        if any(
            field.strip().casefold() == package_id.casefold()
            for field in fields
        ):
            return True

    return False


def check_for_update(tool):
    """Safely check whether a WinGet package has an available update."""

    package_id = tool.get("package_id")

    if not package_id:
        return {
            "available": False,
            "message": "No package ID configured."
        }

    if shutil.which("winget") is None:
        return {
            "available": False,
            "message": "WinGet is not available."
        }

    try:
        installed = subprocess.run(
            [
                "winget", "list",
                "--id", package_id,
                "--exact"
            ],
            capture_output=True,
            text=True,
            timeout=60
        )

        installed_output = installed.stdout + "\n" + installed.stderr

        if installed.returncode != 0:
            return {
                "available": False,
                "message": "WinGet could not check the installed package."
            }

        if not package_exists_in_output(installed_output, package_id):
            return {
                "available": False,
                "message": (
                    "WinGet does not recognise this installed package. "
                    "Automatic update checking is unavailable."
                )
            }

        update_check = subprocess.run(
            [
                "winget", "list",
                "--id", package_id,
                "--exact",
                "--upgrade-available"
            ],
            capture_output=True,
            text=True,
            timeout=60
        )

        update_output = update_check.stdout + "\n" + update_check.stderr

        if update_check.returncode != 0:
            return {
                "available": False,
                "message": "WinGet update check failed."
            }

        if package_exists_in_output(update_output, package_id):
            return {
                "available": True,
                "message": "An update is available."
            }

        return {
            "available": False,
            "message": (
                "WinGet recognises the installed package, "
                "but no update is currently available."
            )
        }

    except (subprocess.TimeoutExpired, OSError) as error:
        return {
            "available": False,
            "message": f"Update check failed: {error}"
        }


def update_tool(tool):
    """Upgrade a software tool after user confirmation."""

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

    confirmation = input(
        "Do you want to install this update? (y/n): "
    )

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

        if result.returncode != 0:
            return {
                "success": False,
                "message": (
                    f"Update failed (exit code {result.returncode})."
                )
            }

        print("\nUpdate command completed.")
        print("Verifying installation...")

        check = check_tool_version(
            tool["executable"],
            tool["version_args"],
            tool.get("path")
        )

        if check["found"] and check["version_checked"]:
            return {
                "success": True,
                "message": (
                    f"{tool['name']} update process completed. "
                    f"Verified version: {check['version']}"
                )
            }

        return {
            "success": False,
            "message": (
                "WinGet completed the update command, "
                "but executable verification failed."
            )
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
