
import shutil
import subprocess

from manager.version_checker import (
    check_tool_version,
    is_version_compatible
)


def install_tool(tool):
    """Install a tool and verify its installed version."""

    package_manager = tool.get("package_manager")
    package_id = tool.get("package_id")

    if not package_manager or not package_id:
        return {
            "success": False,
            "verified": False,
            "message": "No supported installation method configured."
        }

    if shutil.which(package_manager) is None:
        return {
            "success": False,
            "verified": False,
            "message": f"{package_manager} is not available on this system."
        }

    print(f"\nTool: {tool['name']}")
    print(f"Package Manager: {package_manager}")
    print(f"Package ID: {package_id}")

    confirmation = input("Do you want to install this tool? (y/n): ")

    if confirmation.strip().lower() != "y":
        return {
            "success": False,
            "verified": False,
            "message": "Installation cancelled by user."
        }

    if package_manager == "winget":
        command = [
            "winget", "install",
            "--id", package_id,
            "--exact",
            "--accept-source-agreements",
            "--accept-package-agreements"
        ]

    elif package_manager == "apt":
        command = [
            "sudo", "apt-get", "install", "-y", package_id
        ]

    else:
        return {
            "success": False,
            "verified": False,
            "message": f"Unsupported package manager: {package_manager}"
        }

    try:
        result = subprocess.run(command, timeout=1800)

        if result.returncode != 0:
            return {
                "success": False,
                "verified": False,
                "message": (
                    f"{package_manager} installation failed "
                    f"(exit code {result.returncode})."
                )
            }

        print("\nInstallation command completed.")
        print("Verifying installation...")

        check = check_tool_version(
            tool["executable"],
            tool["version_args"],
            tool.get("path")
        )

        if not check["found"] or not check["version_checked"]:
            return {
                "success": True,
                "verified": False,
                "message": (
                    "Installation command completed, but executable "
                    "verification failed. Check the installation path."
                )
            }

        compatible = is_version_compatible(
            check["version"],
            tool.get("minimum_version"),
            tool.get("maximum_version")
        )

        if not compatible:
            return {
                "success": True,
                "verified": False,
                "message": (
                    f"{tool['name']} was installed, but its version "
                    f"{check['version']} does not meet the configured "
                    "version requirements."
                )
            }

        return {
            "success": True,
            "verified": True,
            "message": (
                f"{tool['name']} installed and verified successfully. "
                f"Version: {check['version']}"
            )
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "verified": False,
            "message": "Installation timed out."
        }

    except (OSError, ValueError) as error:
        return {
            "success": False,
            "verified": False,
            "message": f"Installation or verification failed: {error}"
        }
