

import shutil
import subprocess

from manager.version_checker import check_tool_version


def install_tool(tool):
    """
    Install a software tool using WinGet
    and verify its installation afterward.
    """

    package_manager = tool.get("package_manager")
    package_id = tool.get("package_id")

    if package_manager != "winget" or not package_id:
        return {
            "success": False,
            "verified": False,
            "message": "No supported installation method configured."
        }

    if shutil.which("winget") is None:
        return {
            "success": False,
            "verified": False,
            "message": "WinGet is not available on this system."
        }

    print(f"\nTool: {tool['name']}")
    print(f"Package ID: {package_id}")

    confirmation = input("Do you want to install this tool? (y/n): ")

    if confirmation.strip().lower() != "y":
        return {
            "success": False,
            "verified": False,
            "message": "Installation cancelled by user."
        }

    command = [
        "winget",
        "install",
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
                "verified": False,
                "message": f"WinGet installation failed (exit code {result.returncode})."
            }

        print("\nInstallation command completed.")
        print("Verifying installation...")

        check = check_tool_version(
            tool["executable"],
            tool["version_args"],
            tool.get("path")
        )

        if check["found"] and check["version_checked"]:
            return {
                "success": True,
                "verified": True,
                "message": (
                    f"{tool['name']} installed and verified successfully. "
                    f"Version: {check['version']}"
                )
            }

        return {
            "success": True,
            "verified": False,
            "message": (
                "WinGet completed successfully, but executable "
                "verification failed. Check the installation path."
            )
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "verified": False,
            "message": "Installation timed out."
        }

    except OSError as error:
        return {
            "success": False,
            "verified": False,
            "message": f"Could not execute WinGet: {error}"
        }
