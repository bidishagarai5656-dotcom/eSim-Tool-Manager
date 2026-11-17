

from manager.version_checker import check_tool_version


def check_dependencies(tools):
    """
    Check the installation status of all configured dependencies.
    """

    results = []

    for tool in tools:
        status = check_tool_version(
            tool["executable"],
            tool["version_args"],
            tool.get("path")
        )

        if status["found"] and status["version_checked"]:
            state = "Installed"
        elif status["found"]:
            state = "Version check failed"
        else:
            state = "Missing"

        results.append({
            "name": tool["name"],
            "status": state,
            "version": status["version"]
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
        dependency["name"]
        for dependency in results
        if dependency["status"] == "Missing"
    ]

    failed = [
        dependency["name"]
        for dependency in results
        if dependency["status"] == "Version check failed"
    ]

    if missing:
        print("\nMissing dependencies:", ", ".join(missing))

    if failed:
        print("\nVersion check failed:", ", ".join(failed))

    if not missing and not failed:
        print("\nAll configured dependencies are installed and verified.")
