
from manager.tool_registry import load_tools
from manager.version_checker import check_tool_version, is_version_compatible
from manager.installer import install_tool
from manager.updater import update_tool
from manager.action_logger import log_action
from manager.dependency_checker import (
    check_dependencies,
    display_dependencies
)


def select_tool(available_tools, action):
    """Display tools and let the user select one."""

    print(f"\n========== Available Tools for {action} ==========\n")

    for index, tool in enumerate(available_tools, start=1):
        print(f"{index}. {tool['name']}")

    selection = input(
        f"\nEnter the tool number to {action}: "
    ).strip()

    if not selection.isdigit():
        print("Invalid selection.")
        return None

    index = int(selection) - 1

    if index < 0 or index >= len(available_tools):
        print("Invalid selection.")
        return None

    return available_tools[index]


def main():
    tools = load_tools()

    if not tools:
        print("No tools found in the configuration.")
        return

    while True:
        print("\n======================================")
        print("       eSim Automated Tool Manager")
        print("======================================")
        print("\n1. Check installed tools")
        print("2. Install a tool")
        print("3. Update a tool")
        print("4. Check dependencies")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        # Option 1: Check installed tools
        if choice == "1":
            print("\n========== Installed Tools ==========\n")

            for tool in tools:
                result = check_tool_version(
                    tool["executable"],
                    tool["version_args"],
                    tool.get("path")
                )

                print(f"Tool: {tool['name']}")

                if result["found"] and result["version_checked"]:
                    compatible = is_version_compatible(
                        result["version"],
                        tool.get("minimum_version"),
                        tool.get("maximum_version")
                    )

                    if compatible:
                        print("Status: Installed and compatible")
                    else:
                        print("Status: Version requirement not met")

                    print(f"Version: {result['version']}")

                    if tool.get("minimum_version"):
                        print(f"Minimum required: {tool['minimum_version']}")

                    if tool.get("maximum_version"):
                        print(f"Maximum allowed: {tool['maximum_version']}")

                elif result["found"]:
                    print("Status: Version check failed")

                else:
                    print("Status: Not installed")

                print("-" * 40)

        # Option 2: Install a tool
        elif choice == "2":
            installable_tools = [
                tool for tool in tools
                if tool.get("package_manager")
                and tool.get("package_id")
            ]

            if not installable_tools:
                print("\nNo installable tools are configured.")
                continue

            tool = select_tool(installable_tools, "install")

            if tool is None:
                continue

            result = install_tool(tool)
            print("\n" + result["message"])

            log_action(
                "INSTALL",
                tool["name"],
                "SUCCESS" if result["success"] and result["verified"] else "FAILED",
                result["message"]
            )

        # Option 3: Update a tool
        elif choice == "3":
            updatable_tools = [
                tool for tool in tools
                if tool.get("package_manager")
                and tool.get("package_id")
            ]

            if not updatable_tools:
                print("\nNo updatable tools are configured.")
                continue

            tool = select_tool(updatable_tools, "update")

            if tool is None:
                continue

            result = update_tool(tool)
            print("\n" + result["message"])

            log_action(
                "UPDATE",
                tool["name"],
                "SUCCESS" if result["success"] else "FAILED",
                result["message"]
            )

        # Option 4: Check dependencies
        elif choice == "4":
            results = check_dependencies(tools)
            display_dependencies(results)

        # Option 5: Exit
        elif choice == "5":
            print("\nExiting eSim Automated Tool Manager.")
            break

        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()
