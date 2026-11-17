
# eSim Automated Tool Manager

A Python-based command-line application developed for automating the installation, version checking, updating, and dependency management of external tools used in the eSim environment.

## Project Overview

eSim relies on several external software tools for circuit design, simulation, and digital hardware development. Managing these tools manually can be time-consuming.

The eSim Automated Tool Manager provides a centralized interface to detect installed tools, check their versions, install supported tools, manage updates, and verify dependencies.

## Key Features

- **Tool Detection:** Detects installed software using configured executable paths and system PATH.
- **Version Checking:** Retrieves and displays the installed version of each supported tool.
- **Automated Installation:** Installs supported tools using Windows Package Manager (WinGet).
- **Update Management:** Checks for available updates and allows users to upgrade supported tools.
- **Dependency Verification:** Generates a report showing the installation and version status of configured dependencies.
- **Command-Line Interface:** Provides a simple interactive menu for managing tools.

## Supported Tools

| Tool | Purpose | Management |
|---|---|---|
| Git | Version control | Detection and version checking |
| Python | Programming environment | Detection and version checking |
| KiCad | Electronic design automation | Installation, updates and version checking |
| Ngspice | Circuit simulation | Detection and version checking |
| GHDL | VHDL simulation | Installation, updates and version checking |

**Note:** Automated installation and updates are currently supported through WinGet for KiCad and GHDL. Other tools are detected using their configured executable paths.

## Technologies Used

- Python 3.11
- Windows 11
- Windows Package Manager (WinGet)
- JSON
- Python unittest framework

## Project Structure

```text
eSim-Tool-Manager/
│
├── manager/
│   ├── __init__.py
│   ├── version_checker.py
│   ├── tool_registry.py
│   ├── installer.py
│   ├── updater.py
│   └── dependency_checker.py
│
├── config/
│   └── tools.json
│
├── tests/
│   ├── test_version_checker.py
│   └── test_installer.py
│
├── main.py
├── README.md
└── requirements.txt
```

## Requirements

- Windows 10 or Windows 11
- Python 3.11 or later
- Windows Package Manager (WinGet)

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd eSim-Tool-Manager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Run the application

```bash
python main.py
```

## Application Menu

The application provides the following options:

1. Check installed tools
2. Install a tool
3. Update a tool
4. Check dependencies
5. Exit

## Running Tests

Execute the following command from the project root:

```bash
python -m unittest discover -s tests -v
```

The project includes unit tests for:

- Tool detection when an executable is unavailable.
- Successful version detection.
- Installation cancellation.
- Successful installation and verification.

## Implementation Details

The application is organized into independent Python modules:

- `tool_registry.py`: Loads tool information from the JSON configuration.
- `version_checker.py`: Detects executables and retrieves their versions.
- `installer.py`: Handles supported software installations through WinGet.
- `updater.py`: Checks for available updates and performs upgrades.
- `dependency_checker.py`: Checks and reports the status of configured dependencies.
- `main.py`: Provides the command-line interface.

## Current Testing Status

The application has been tested on Windows 11.

Configured dependencies successfully detected during testing:

- Git 2.53.0
- Python 3.11.9
- KiCad 10.0.8
- Ngspice 47
- GHDL 6.0.0

Four unit tests have passed successfully.

## Future Improvements

- Cross-platform support for Linux and macOS.
- Automated installation support for additional dependencies.
- Improved logging and error reporting.
- Configuration management for installation paths.
- Additional unit and integration tests.

## Author

Developed as part of the FOSSEE eSim Winter Internship 2026 project.
