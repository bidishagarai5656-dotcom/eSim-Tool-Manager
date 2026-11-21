# Software Design Document
## eSim Automated Tool Manager

**Project:** FOSSEE eSim Winter Internship 2026 – Task 5
**Programming Language:** Python 3.11
**Platforms:** Windows and Debian/Ubuntu-based Linux
**Application Type:** Command-Line Interface (CLI)

---

## 1. Introduction

eSim is an open-source Electronic Design Automation (EDA) tool used for electronic circuit design and simulation. It relies on several external software tools, including KiCad, Ngspice and GHDL, to perform different operations.

Managing these dependencies manually can be time-consuming, particularly when users need to install software, verify versions, configure executable paths and check for updates.

The **eSim Automated Tool Manager** is a Python-based application designed to provide a centralized interface for managing external tools required by the eSim environment.

The application detects installed software, checks version compatibility, installs supported tools, manages updates and generates dependency verification reports.

The current implementation supports Windows and Debian/Ubuntu-based Linux distributions through platform-specific package managers.

## 2. Problem Statement

The eSim environment depends on multiple external tools that must be installed and maintained separately.

Manual dependency management can lead to several difficulties:

- Difficulty identifying whether required tools are installed.
- Time-consuming manual version verification.
- Challenges in managing software updates.
- Incorrect or missing executable paths.
- Lack of a centralized dependency status report.
- Difficulty managing tools across different operating systems.

This project addresses these challenges through a modular command-line application that simplifies external tool management.

## 3. Project Objectives

The main objectives are:

1. To detect installed external tools and retrieve their versions.
2. To automate the installation of supported tools using package managers.
3. To check for available software updates and perform upgrades.
4. To verify the installation status and version compatibility of configured dependencies.
5. To provide a centralized command-line interface for tool management.

## 4. Scope of the Project

The current prototype supports:

- Windows 10/11.
- Debian/Ubuntu-based Linux distributions using APT.

It supports the detection and version checking of:

- Git
- Python
- KiCad
- Ngspice
- GHDL

Automated installation and update operations are supported through:

- **Windows:** WinGet for configured KiCad and GHDL packages.
- **Linux:** APT for configured packages.

The application also supports platform-specific tool configurations, version compatibility checking, dependency verification and action logging.

The current implementation focuses on command-line-based tool management.

**Platform limitation:** Linux functionality has been tested using mocked package-manager commands on Windows. Testing on an actual Linux environment is still required.

## 5. System Architecture

The application follows a modular architecture in which each module performs a specific responsibility.

The main components are:

- **Main Controller:** Handles user interaction and coordinates application operations.
- **Tool Registry:** Loads platform-specific tool information from the JSON configuration file.
- **Version Checker:** Detects executables, retrieves software versions and validates version requirements.
- **Installer:** Handles supported software installation operations through WinGet or APT.
- **Updater:** Checks for available updates and performs software upgrades through WinGet or APT.
- **Dependency Checker:** Verifies configured dependencies and generates a status report.
- **Action Logger:** Records installation and update activities in a log file.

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
     Tool Registry   Installer          Updater
          |              |                |
          v              v                v
      tools.json     WinGet / APT     WinGet / APT
          |
          v
    Version Checker
          |
          v
   Executable Detection
          |
          v
    Version Retrieval
          |
          v
 Version Compatibility
          |
          v
 Dependency Checker
          |
          v
     Status Report

          main.py
             |
             v
       Action Logger
             |
             v
       actions.log
```

The main controller coordinates the modules. The dependency checker uses the tool registry and version checker to verify configured tools. The installer and updater use platform-specific package managers. Installation and update activities are recorded by the action logger.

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

It also records installation and update results through the action logger.

### 6.2 tool_registry.py – Tool Configuration Manager

This module loads the supported tool information from `config/tools.json`.

It identifies the current operating system and selects the corresponding tool configuration.

The configuration contains:

- Tool name.
- Category.
- Executable name.
- Version-checking arguments.
- Installation path, where applicable.
- Package manager information.
- Package identifier, where applicable.
- Minimum and optional maximum version requirements.

Using a JSON configuration file makes it easier to add or modify tool information without changing the main application logic.

### 6.3 version_checker.py – Version Detection and Compatibility Module

This module identifies whether a configured executable is available and retrieves its version.

Its operation follows these steps:

1. Checks the configured installation path.
2. Expands environment variables in the configured path.
3. Searches the system PATH if the configured path is unavailable.
4. Executes the appropriate version command.
5. Captures the command output.
6. Extracts and returns version information.
7. Checks whether the detected version satisfies configured version requirements.

The module supports minimum and maximum version validation.

It also handles errors such as missing executables, execution failures and command timeouts.

### 6.4 installer.py – Installation Module

This module manages the installation of supported tools through platform-specific package managers.

The installation process:

1. Checks whether the configured package manager is available.
2. Validates the package manager and package identifier.
3. Requests user confirmation.
4. Executes the appropriate installation command.
5. Verifies the installation using the version checker.
6. Checks the installed version against configured requirements.

On Windows, installation is handled through WinGet.

On Debian/Ubuntu-based Linux systems, installation is handled through APT and may require administrator privileges through `sudo`.

Installation verification helps distinguish between a completed package-manager operation and a successfully detected executable.

### 6.5 updater.py – Update Management Module

This module checks whether a newer version of a supported package is available.

Its operation follows these steps:

1. Checks whether the configured package manager is available.
2. Checks whether the package is recognised by the package manager.
3. Checks whether an upgrade is available.
4. Reports when no update is available.
5. Requests user confirmation before upgrading.
6. Executes the upgrade command after confirmation.
7. Verifies the resulting installed version.

On Windows, the module uses WinGet to check and perform upgrades.

On Linux, it uses APT to simulate an upgrade check before performing an upgrade.

The application does not automatically upgrade software without user confirmation.

### 6.6 dependency_checker.py – Dependency Verification Module

This module checks the installation status and version compatibility of all configured dependencies.

It classifies each tool into the following states:

- **Installed:** The executable is detected, its version is retrieved and it satisfies the configured version requirements.
- **Missing:** The executable cannot be located.
- **Version check failed:** The executable exists, but its version could not be verified.
- **Version requirement not met:** The installed version does not satisfy the configured requirements.
- **Invalid version requirement:** The configured version requirement cannot be interpreted.

Finally, it generates a readable dependency report.

### 6.7 action_logger.py – Action Logging Module

This module maintains a record of installation and update activities.

It uses Python's built-in `logging` module to record:

- Date and time of the action.
- Action performed.
- Tool name.
- Operation status.
- Additional details.

The log file is generated automatically at:

`logs/actions.log`

This provides a basic record of software management operations.

## 7. Configuration Design

The project uses a JSON file named `tools.json` to maintain platform-specific tool information.

Each tool has a common identity and separate configurations for supported operating systems.

A simplified example is shown below:

```json
{
    "tools": [
        {
            "name": "Git",
            "category": "Development",
            "platforms": {
                "windows": {
                    "executable": "git",
                    "version_args": ["--version"],
                    "minimum_version": "2.0.0"
                },
                "linux": {
                    "executable": "git",
                    "version_args": ["--version"],
                    "package_manager": "apt",
                    "package_id": "git",
                    "minimum_version": "2.0.0"
                }
            }
        }
    ]
}
```

The actual configuration contains the supported tools and their respective platform-specific settings.

This configuration-based approach improves modularity and makes the system easier to maintain.

## 8. System Workflow

The overall workflow of the application is as follows:

1. The application starts and identifies the operating system.
2. The tool registry loads the corresponding configuration.
3. The command-line menu is displayed.
4. The user selects an operation.
5. The main controller invokes the corresponding module.
6. The selected module performs the requested operation.
7. Results are returned to the main controller.
8. Installation and update activities are recorded in the log file.
9. The application displays the result.
10. The menu is displayed again until the user exits.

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
 Identify Operating System
         |
         v
 Select Package Manager
      WinGet / APT
         |
         v
 Check Package Manager
      Availability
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
  Check Version Compatibility
         |
         v
  Record Action in Log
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
 Identify Operating System
         |
         v
 Select Package Manager
      WinGet / APT
         |
         v
 Check Package Recognition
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
 Verify Installed Version
      |
      v
 Record Action in Log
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
- Unsupported operating systems.
- Missing package managers.
- Unsupported installation methods.
- Invalid user selections.
- Installation cancellation.
- Update cancellation.
- Package-manager command failures.
- Unrecognised packages during update checking.
- Command execution timeouts.
- Failed version verification.
- Invalid version requirements.

These mechanisms help prevent common failures from terminating the application unexpectedly.

## 10. Testing Strategy

The project uses Python's built-in `unittest` framework.

Unit tests are implemented across four test modules:

- `test_version_checker.py`
- `test_installer.py`
- `test_updater.py`
- `test_action_logger.py`

The current test suite contains **23 test cases** covering:

| Module | Testing Areas |
|---|---|
| Version Checker | Executable detection, version retrieval, path expansion and version compatibility |
| Installer | WinGet and APT installation handling, success and cancellation |
| Updater | WinGet and APT update checks, available updates and cancellation |
| Action Logger | Successful and failed action logging |

The unit tests use mocking to simulate external commands and user input. Therefore, these tests do not perform actual software installations or upgrades.

### 10.1 Dependency Verification

The dependency checker was manually executed on the Windows development system.

The following tools were detected:

| Tool | Detected Version |
|---|---|
| Git | 2.53.0.windows.1 |
| Python | 3.11.9 |
| KiCad | 10.0.8 |
| Ngspice | 47 |
| GHDL | 6.0.0 |

All five detected versions satisfied their configured minimum version requirements.

### 10.2 Update Verification

The application's update-checking functionality was manually tested for KiCad and GHDL on Windows.

- WinGet successfully recognised both packages.
- No updates were available for either package during testing.

### 10.3 Test Execution

The complete test suite can be executed using:

```powershell
python -m unittest discover -s tests -v
```

**Latest verified test result:** 23 tests executed, 23 passed, 0 failed.

Python syntax compilation and JSON configuration validation were also completed successfully.

### 10.4 Platform Testing Status

Windows functionality was manually tested on the development system.

Linux package-manager operations and platform-specific functionality were tested using mocked commands. Actual execution on a Debian/Ubuntu-based Linux machine remains pending.

## 11. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Application development |
| JSON | Platform-specific tool configuration |
| WinGet | Windows software installation and updates |
| APT | Linux software installation and updates |
| subprocess | External command execution |
| shutil | Executable detection |
| platform | Operating system identification |
| logging | Action logging |
| unittest | Unit testing |

## 12. Current Limitations

The current prototype has the following limitations:

1. Linux package management is limited to Debian/Ubuntu-based distributions using APT.
2. Linux functionality has not yet been verified on a real Linux system.
3. Automated installation and updates depend on the configured package manager and package availability.
4. The application provides a command-line interface rather than a graphical interface.
5. Installation path changes after software upgrades may require configuration updates.
6. Action logging currently focuses on installation and update activities.

## 13. Future Enhancements

Potential future improvements include:

- Support for additional Linux distributions and package managers.
- Support for macOS.
- Graphical user interface.
- Automated installation support for more eSim dependencies.
- More detailed installation and update history.
- Improved executable path discovery and configuration.
- More extensive integration testing on real operating systems.

## 14. Conclusion

The eSim Automated Tool Manager provides a modular approach to managing external software dependencies required by the eSim environment.

By combining executable detection, version checking, compatibility validation, supported installation and update operations, dependency verification and action logging, the application reduces the effort involved in manual software management.

The platform-specific configuration and modular architecture provide a foundation for further improvements and additional tool integrations.
