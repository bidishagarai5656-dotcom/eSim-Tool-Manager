



import os
import shutil
import subprocess


def check_tool_version(executable, version_args, configured_path=None):
    """
    Detect a tool and retrieve its version.
    Checks the configured installation path first,
    then searches the system PATH.
    """

    tool_path = None

    # Check configured installation path
    if configured_path:
        configured_path = os.path.expandvars(configured_path)

        if os.path.isfile(configured_path):
            tool_path = configured_path

    # Fall back to system PATH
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

        # Extract Ngspice version
        if executable == "ngspice_con":
            output = next(
                (
                    word
                    for line in output.splitlines()
                    for word in line.split()
                    if word.startswith("ngspice-")
                ),
                output
            )

        # Extract GHDL version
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
