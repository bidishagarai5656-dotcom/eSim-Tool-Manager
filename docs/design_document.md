# Software Design Document
## eSim Automated Tool Manager

**Project:** FOSSEE eSim Winter Internship 2026 – Task 5  
**Programming Language:** Python 3.11  
**Platform:** Windows 11  
**Application Type:** Command-Line Interface (CLI)

---

## 1. Introduction

eSim is an open-source Electronic Design Automation (EDA) tool used for electronic circuit design and simulation. It relies on several external software tools, including KiCad, Ngspice and GHDL, to perform different operations.

Managing these dependencies manually can be time-consuming, particularly when users need to install software, verify versions, configure executable paths and check for updates.

The **eSim Automated Tool Manager** is a Python-based application designed to provide a centralized interface for managing external tools required by the eSim environment.

The application supports installation and update operations for configured tools, detects installed software, checks software versions and generates dependency verification reports.

## 2. Problem Statement

The eSim environment depends on multiple external tools that must be installed and maintained separately.

Manual dependency management can lead to several difficulties:

- Difficulty identifying whether required tools are installed.
- Time-consuming manual version verification.
- Challenges in managing software updates.
- Incorrect or missing executable paths.
- Lack of a centralized dependency status report.

This project addresses these challenges through a modular command-line application that simplifies external tool management.

## 3. Project Objectives

The main objectives are:

1. To detect installed external tools and retrieve their versions.
2. To automate the installation of supported tools using a package manager.
3. To check for available software updates and perform upgrades.
4. To verify the installation status of configured dependencies.
5. To provide a centralized command-line interface for tool management.

## 4. Scope of the Project

The current prototype is designed for Windows-based systems.

It supports the detection and version checking of:

- Git
- Python
- KiCad
- Ngspice
- GHDL

Automated installation and update operations are implemented through Windows Package Manager (WinGet) for KiCad and GHDL.

Other configured tools are detected using their executable paths or the system PATH.

The application currently focuses on command-line-based tool management.

## 5. System Architecture

The application follows a modular architecture in which each module performs a specific responsibility.

The main components are:

- **Main Controller:** Handles user interaction and coordinates application operations.
- **Tool Registry:** Loads tool information from the JSON configuration file.
- **Version Checker:** Detects executables and retrieves software versions.
- **Installer:** Handles supported software installation operations.
- **Updater:** Checks for available updates and performs software upgrades.
- **Dependency Checker:** Verifies configured dependencies and generates a status report.

### Architecture Diagram

```text
                       USER
                         |
                         v
               +--------------------+
               |      main.py       |
               |   CLI Interface    |
               +--------------------+
                         |
          +--------------+----------------+
          |              |                |
          v              v                v
    Tool Registry    Installer          Updater
          |              |                |
          v              v                v
      tools.json       WinGet            WinGet
          |
          v
    +-------------------+
    |  Version Checker  |
    +-------------------+
          |
          v
   Executable Detection
          |
          v
     Version Retrieval
          ^
          |
   Dependency Checker
          |
          v
     Status Report
```

The main controller coordinates the modules. The dependency checker uses the tool registry and version checker to verify the configured tools.

## 6. Module Description

### 6.1 main.py – Main Controller

The main module provides the command-line interface and coordinates the different operations.

It presents five options:

1. Check installed tools.
2. Install a tool.
3. Update a tool.
4. Check dependencies.
5. Exit the application.

It receives user input and invokes the appropriate functions from the manager package.

### 6.2 tool_registry.py – Tool Configuration Manager

This module loads the supported tool information from `config/tools.json`.

The configuration contains:

- Tool name.
- Executable name.
- Version-checking arguments.
- Installation path, where applicable.
- Package manager information.
- Package identifier, where applicable.

Using a JSON configuration file makes it easier to add or modify tool information without changing the main application logic.

### 6.3 version_checker.py – Version Detection Module

This module identifies whether a configured executable is available.

Its operation follows these steps:

1. Checks the configured installation path.
2. Searches the system PATH if the configured path is unavailable.
3. Executes the appropriate version command.
4. Captures the command output.
5. Extracts and returns the version information.

The module also handles errors such as missing executables, execution failures and command timeouts.

### 6.4 installer.py – Installation Module

This module manages the installation of supported tools through Windows Package Manager.

The installation process:

1. Checks whether WinGet is available.
2. Validates the package manager and package identifier.
3. Requests user confirmation.
4. Executes the installation command.
5. Verifies the installation using the version checker.

Installation verification helps distinguish between a completed package-manager operation and a successfully detected executable.

### 6.5 updater.py – Update Management Module

This module checks whether a newer version of a supported package is available.

Its operation follows these steps:

1. Checks whether WinGet is available.
2. Checks whether WinGet recognises the installed package using its package identifier.
3. Checks whether an upgrade is available.
4. Reports when no update is available.
5. Requests user confirmation before upgrading.
6. Executes the upgrade command after confirmation.
7. Reports the operation result.

If WinGet cannot recognise a package, the application reports that automatic update checking is unavailable for that package instead of incorrectly reporting it as up to date.

### 6.6 dependency_checker.py – Dependency Verification Module

This module checks the installation status of all configured dependencies.

It classifies each tool into one of three states:

- **Installed:** The executable is detected and its version is retrieved.
- **Missing:** The executable cannot be located.
- **Version check failed:** The executable exists, but its version could not be verified.

Finally, it generates a readable dependency report.

## 7. Configuration Design

The project uses a JSON file named `tools.json` to maintain tool-specific information.

A simplified example is shown below:

```json
{
    "tools": [
        {
            "name": "Git",
            "executable": "git",
            "version_args": ["--version"],
            "category": "Development"
        },
        {
            "name": "KiCad",
            "executable": "kicad-cli",
            "version_args": ["version"],
            "category": "Circuit Design",
            "package_manager": "winget",
            "package_id": "KiCad.KiCad"
        }
    ]
}
```

This configuration-based approach improves modularity and makes the system easier to maintain.

## 8. System Workflow

The overall workflow of the application is as follows:

1. The application starts and loads the tool configuration.
2. The command-line menu is displayed.
3. The user selects an operation.
4. The main controller invokes the corresponding module.
5. The selected module performs the requested operation.
6. Results are returned to the main controller.
7. The application displays the result.
8. The menu is displayed again until the user exits.

### Installation Workflow

```text
       Start
         |
         v
  Select Install Tool
         |
         v
  Select Supported Tool
         |
         v
  Check WinGet Availability
         |
         v
  Request User Confirmation
         |
         v
  Execute Installation
         |
         v
  Verify Installation
         |
         v
  Display Result
         |
         v
        End
```

### Update Workflow

```text
       Start
         |
         v
   Select Update Tool
         |
         v
   Check WinGet Availability
         |
         v
  Verify Package Recognition
         |
         v
  Check Available Upgrade
         |
         v
   Upgrade Available?
       /       \
     Yes        No
      |          |
      v          v
  Ask User    Report No
 Confirmation  Update
      |
      v
  Execute Upgrade
      |
      v
  Display Result
      |
      v
     End
```

## 9. Error Handling

The application incorporates basic error handling to improve reliability.

The following situations are handled:

- Missing executable files.
- Invalid JSON configuration.
- Missing WinGet installation.
- Unsupported installation methods.
- Invalid user selections.
- Installation cancellation.
- Package-manager command failures.
- Unrecognised packages during update checking.
- Command execution timeouts.
- Failed version verification.

These mechanisms help prevent common failures from terminating the application unexpectedly.

## 10. Testing Strategy

The project uses Python's built-in `unittest` framework.

Unit tests are implemented for the version checker, installer and updater.

The current test suite contains eight test cases:

| Module | Test Case | Expected Result |
|---|---|---|
| Version Checker | `test_tool_not_found` | Tool reported as missing |
| Version Checker | `test_version_detected` | Correct version detected |
| Installer | `test_install_cancelled` | Installation stopped |
| Installer | `test_install_success` | Installation operation verified |
| Updater | `test_no_update_available` | No update reported |
| Updater | `test_package_not_recognised` | Unrecognised package reported |
| Updater | `test_update_available` | Available update detected |
| Updater | `test_update_cancelled` | Upgrade stopped after cancellation |

The unit tests use mocking to simulate external commands and user input. Therefore, these tests do not perform actual software installations or upgrades.

### 10.1 Dependency Verification

The dependency checker was manually executed to verify the configured tools on the development system.

The following tools were detected:

| Tool | Detected Version |
|---|---|
| Git | 2.53.0 |
| Python | 3.11.9 |
| KiCad | 10.0.8 |
| Ngspice | 47 |
| GHDL | 6.0.0 |

### 10.2 Update Verification

The application's update-checking functionality was manually tested for KiCad and GHDL.

- WinGet successfully recognised both packages.
- No updates were available for either package during testing.

### 10.3 Test Execution

The complete test suite can be executed using:

```powershell
python -m unittest discover -s tests -v
```

**Latest test result:** 8 tests executed, 8 passed, 0 failed.

## 11. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| JSON | Tool configuration |
| WinGet | Software installation and updates |
| subprocess | External command execution |
| shutil | Executable detection |
| unittest | Unit testing |

## 12. Current Limitations

The current prototype has the following limitations:

1. Automated installation and updates are currently limited to tools configured with WinGet.
2. Ngspice is detected through its configured executable path but does not currently have automated installation support.
3. The current implementation is designed and tested for Windows.
4. The application provides a command-line interface rather than a graphical interface.
5. Installation path changes after software upgrades may require configuration updates.

## 13. Future Enhancements

Potential future improvements include:

- Cross-platform support for Linux and macOS.
- Additional package-manager integrations.
- Automated installation support for more eSim dependencies.
- Improved logging and installation history.
- Automatic executable path discovery and configuration.
- More extensive unit and integration testing.
- A graphical user interface.

## 14. Conclusion

The eSim Automated Tool Manager provides a modular approach to managing external software dependencies required by the eSim environment.

By combining executable detection, version checking, supported installation and update operations, and dependency verification, the application reduces the effort involved in manual software management.

The modular architecture and configuration-driven design provide a foundation for further improvements and additional tool integrations.