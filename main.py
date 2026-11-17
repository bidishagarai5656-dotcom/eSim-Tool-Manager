

from manager.tool_registry import load_tools
from manager.version_checker import check_tool_version
from manager.installer import install_tool
from manager.updater import update_tool
from manager.dependency_checker import (
    check_dependencies,
    display_dependencies
)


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
                    print("Status: Installed")
                    print(f"Version: {result['version']}")

                elif result["found"]:
                    print("Status: Version check failed")

                else:
                    print("Status: Not installed")

                print("-" * 40)

        # Option 2: Install a tool
        elif choice == "2":
            installable_tools = [
                tool for tool in tools
                if tool.get("package_manager") == "winget"
                and tool.get("package_id")
            ]

            if not installable_tools:
                print("\nNo installable tools are configured.")
                continue

            print("\n========== Available Tools ==========\n")

            for index, tool in enumerate(installable_tools, start=1):
                print(f"{index}. {tool['name']}")

            selection = input(
                "\nEnter the tool number to install: "
            ).strip()

            if not selection.isdigit():
                print("Invalid selection.")
                continue

            index = int(selection) - 1

            if index < 0 or index >= len(installable_tools):
                print("Invalid selection.")
                continue

            tool = installable_tools[index]

            result = install_tool(tool)

            print("\n" + result["message"])

        # Option 3: Update a tool
        elif choice == "3":
            updatable_tools = [
                tool for tool in tools
                if tool.get("package_manager") == "winget"
                and tool.get("package_id")
            ]

            if not updatable_tools:
                print("\nNo updatable tools are configured.")
                continue

            print("\n========== Updatable Tools ==========\n")

            for index, tool in enumerate(updatable_tools, start=1):
                print(f"{index}. {tool['name']}")

            selection = input(
                "\nEnter the tool number to update: "
            ).strip()

            if not selection.isdigit():
                print("Invalid selection.")
                continue

            index = int(selection) - 1

            if index < 0 or index >= len(updatable_tools):
                print("Invalid selection.")
                continue

            tool = updatable_tools[index]

            result = update_tool(tool)

            print("\n" + result["message"])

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
