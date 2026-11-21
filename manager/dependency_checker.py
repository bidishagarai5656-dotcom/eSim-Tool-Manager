
from manager.version_checker import (
    check_tool_version,
    is_version_compatible
)


def check_dependencies(tools):
    """
    Check installation status and version requirements
    of all configured dependencies.
    """

    results = []

    for tool in tools:
        status = check_tool_version(
            tool["executable"],
            tool["version_args"],
            tool.get("path")
        )

        if status["found"] and status["version_checked"]:

            try:
                version_valid = is_version_compatible(
                    status["version"],
                    tool.get("minimum_version"),
                    tool.get("maximum_version")
                )

                if version_valid:
                    state = "Installed"
                else:
                    state = "Version requirement not met"

            except ValueError:
                version_valid = False
                state = "Invalid version requirement"

        elif status["found"]:
            version_valid = False
            state = "Version check failed"

        else:
            version_valid = False
            state = "Missing"

        results.append({
            "name": tool["name"],
            "status": state,
            "version": status["version"],
            "version_valid": version_valid
        })

    return results


def display_dependencies(results):
    """Display dependency status in a readable format."""

    print("\n========== Dependency Report ==========\n")

    for dependency in results:
        print(f"Tool: {dependency['name']}")
        print(f"Status: {dependency['status']}")

        if dependency["version"]:
            print(f"Version: {dependency['version']}")

        print("-" * 40)

    missing = [
        item["name"] for item in results
        if item["status"] == "Missing"
    ]

    failed = [
        item["name"] for item in results
        if item["status"] == "Version check failed"
    ]

    incompatible = [
        item["name"] for item in results
        if item["status"] == "Version requirement not met"
    ]

    invalid = [
        item["name"] for item in results
        if item["status"] == "Invalid version requirement"
    ]

    if missing:
        print("\nMissing dependencies:", ", ".join(missing))

    if failed:
        print("\nVersion check failed:", ", ".join(failed))

    if incompatible:
        print("\nVersion requirements not met:", ", ".join(incompatible))

    if invalid:
        print("\nInvalid version requirements:", ", ".join(invalid))

    if not (missing or failed or incompatible or invalid):
        print("\nAll configured dependencies are installed and verified.")
