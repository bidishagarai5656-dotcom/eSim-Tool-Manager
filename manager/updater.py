
import shutil
import subprocess

from manager.version_checker import (
    check_tool_version,
    is_version_compatible
)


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


def check_winget_update(package_id):
    """Check for an update using WinGet."""

    installed = subprocess.run(
        ["winget", "list", "--id", package_id, "--exact"],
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
            "winget", "list", "--id", package_id, "--exact",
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


def check_apt_update(package_id):
    """Check for an available APT upgrade without installing anything."""

    result = subprocess.run(
        [
            "apt-get", "-s", "install",
            "--only-upgrade", package_id
        ],
        capture_output=True,
        text=True,
        timeout=60
    )

    if result.returncode != 0:
        return {
            "available": False,
            "message": "APT update check failed."
        }

    output = result.stdout + "\n" + result.stderr

    for line in output.splitlines():
        fields = line.split()

        if len(fields) >= 2 and fields[0] == "Inst":
            installed_package = fields[1].split(":")[0]

            if installed_package == package_id:
                return {
                    "available": True,
                    "message": "An update is available."
                }

    return {
        "available": False,
        "message": "No update is currently available."
    }


def check_for_update(tool):
    """Check whether a configured package has an available update."""

    package_manager = tool.get("package_manager")
    package_id = tool.get("package_id")

    if not package_id:
        return {
            "available": False,
            "message": "No package ID configured."
        }

    if package_manager == "winget":
        if shutil.which("winget") is None:
            return {
                "available": False,
                "message": "WinGet is not available."
            }

        try:
            return check_winget_update(package_id)

        except (subprocess.TimeoutExpired, OSError) as error:
            return {
                "available": False,
                "message": f"Update check failed: {error}"
            }

    elif package_manager == "apt":
        if shutil.which("apt-get") is None:
            return {
                "available": False,
                "message": "APT is not available."
            }

        try:
            return check_apt_update(package_id)

        except (subprocess.TimeoutExpired, OSError) as error:
            return {
                "available": False,
                "message": f"Update check failed: {error}"
            }

    return {
        "available": False,
        "message": f"Unsupported package manager: {package_manager}"
    }


def update_tool(tool):
    """Upgrade a tool after checking availability and asking for confirmation."""

    package_manager = tool.get("package_manager")
    package_id = tool.get("package_id")

    if not package_id:
        return {
            "success": False,
            "message": "No package ID configured."
        }

    if package_manager == "winget":
        if shutil.which("winget") is None:
            return {
                "success": False,
                "message": "WinGet is not available."
            }

        command = [
            "winget", "upgrade",
            "--id", package_id,
            "--exact",
            "--accept-source-agreements",
            "--accept-package-agreements"
        ]

    elif package_manager == "apt":
        if shutil.which("apt-get") is None:
            return {
                "success": False,
                "message": "APT is not available."
            }

        command = [
            "sudo", "apt-get", "install",
            "-y", "--only-upgrade", package_id
        ]

    else:
        return {
            "success": False,
            "message": f"Unsupported package manager: {package_manager}"
        }

    print(f"\nTool: {tool['name']}")
    print(f"Package Manager: {package_manager}")
    print(f"Package ID: {package_id}")

    update_status = check_for_update(tool)
    print("\nUpdate Status:", update_status["message"])

    if not update_status["available"]:
        return {
            "success": False,
            "message": update_status["message"]
        }

    confirmation = input("Do you want to install this update? (y/n): ")

    if confirmation.strip().lower() != "y":
        return {
            "success": False,
            "message": "Update cancelled by user."
        }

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

        if not check["found"] or not check["version_checked"]:
            return {
                "success": False,
                "message": (
                    "Update command completed, "
                    "but executable verification failed."
                )
            }

        compatible = is_version_compatible(
            check["version"],
            tool.get("minimum_version"),
            tool.get("maximum_version")
        )

        if not compatible:
            return {
                "success": False,
                "message": (
                    f"Update completed, but version {check['version']} "
                    "does not meet the configured version requirements."
                )
            }

        return {
            "success": True,
            "message": (
                f"{tool['name']} update process completed. "
                f"Verified version: {check['version']}"
            )
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "message": "Update process timed out."
        }

    except (OSError, ValueError) as error:
        return {
            "success": False,
            "message": f"Update or verification failed: {error}"
        }
