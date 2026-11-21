
import os
import re
import shutil
import subprocess


def expand_configured_path(path):
    """Expand environment variables in Windows and Linux path formats."""
    if not path:
        return None

    path = os.path.expandvars(path)

    # Also support Windows-style %VARIABLE% paths on Linux.
    path = re.sub(
        r"%([^%]+)%",
        lambda match: os.environ.get(match.group(1), match.group(0)),
        path
    )

    return path


def is_version_compatible(
    installed_version,
    minimum_version=None,
    maximum_version=None
):
    """Check whether an installed version satisfies version requirements."""

    def extract_version(version):
        match = re.search(r"\d+(?:\.\d+)*", str(version))

        if not match:
            return None

        return tuple(int(part) for part in match.group().split("."))

    installed = extract_version(installed_version)

    if installed is None:
        return False

    def compare_versions(first, second):
        length = max(len(first), len(second))
        first = first + (0,) * (length - len(first))
        second = second + (0,) * (length - len(second))
        return first, second

    if minimum_version:
        minimum = extract_version(minimum_version)

        if minimum is None:
            raise ValueError("Invalid minimum version requirement.")

        installed, minimum = compare_versions(installed, minimum)

        if installed < minimum:
            return False

    if maximum_version:
        maximum = extract_version(maximum_version)

        if maximum is None:
            raise ValueError("Invalid maximum version requirement.")

        installed, maximum = compare_versions(installed, maximum)

        if installed > maximum:
            return False

    return True


def check_tool_version(executable, version_args, configured_path=None):
    """
    Detect a tool and retrieve its version.
    Checks the configured installation path first,
    then searches the system PATH.
    """
    tool_path = None

    if configured_path:
        configured_path = expand_configured_path(configured_path)

        if os.path.isfile(configured_path):
            tool_path = configured_path

    if tool_path is None:
        tool_path = shutil.which(executable)

    if tool_path is None:
        return {
            "found": False,
            "version_checked": False,
            "version": None
        }

    try:
        result = subprocess.run(
            [tool_path] + version_args,
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout.strip() or result.stderr.strip()

        if executable in ("ngspice_con", "ngspice"):
            output = next(
                (
                    word
                    for line in output.splitlines()
                    for word in line.split()
                    if word.startswith("ngspice-")
                ),
                output
            )

        if executable == "ghdl":
            for line in output.splitlines():
                if line.strip().startswith("GHDL "):
                    output = " ".join(line.strip().split()[:2])
                    break

        if result.returncode == 0 and output:
            return {
                "found": True,
                "version_checked": True,
                "version": output
            }

        return {
            "found": True,
            "version_checked": False,
            "version": None
        }

    except (subprocess.TimeoutExpired, OSError):
        return {
            "found": True,
            "version_checked": False,
            "version": None
        }
