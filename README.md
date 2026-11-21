# eSim Automated Tool Manager

A Python-based command-line application developed to automate the installation, version checking, updating, and dependency management of external tools used in the eSim environment.

## Project Overview

eSim depends on external software tools for circuit design, simulation, and digital hardware development. Managing these tools manually can be time-consuming.

The eSim Automated Tool Manager provides a centralized interface to detect installed tools, verify their versions, install supported tools, manage updates, and check dependencies.

The application supports Windows and Debian/Ubuntu-based Linux distributions.

## Key Features

- **Tool Detection:** Detects installed software using configured executable paths and system PATH.
- **Version Checking:** Retrieves installed software versions.
- **Version Compatibility:** Checks whether installed versions meet configured minimum and maximum version requirements.
- **Automated Installation:** Installs supported tools using WinGet on Windows and APT on Linux.
- **Update Management:** Checks for available updates and allows users to upgrade supported tools.
- **Dependency Verification:** Generates a report showing installation status and version compatibility.
- **Platform-Specific Configuration:** Loads the appropriate tool configuration based on the operating system.
- **Action Logging:** Records installation and update activities in a log file.
- **Command-Line Interface:** Provides an interactive menu for managing tools.

## Supported Tools

| Tool | Purpose | Management |
|---|---|---|
| Git | Version control | Detection and version checking |
| Python | Programming environment | Detection and version checking |
| KiCad | Electronic design automation | Detection, installation and updates |
| Ngspice | Circuit simulation | Detection and version checking |
| GHDL | VHDL simulation | Detection, installation and updates |

**Package manager support:**
- Windows: WinGet for KiCad and GHDL.
- Linux: APT for configured tools.

Git, Python, and Ngspice are detected and version-checked but are not configured for automated installation or updates on Windows.

## Technologies Used

- Python 3.11
- Windows 10/11 and Debian/Ubuntu-based Linux
- Windows Package Manager (WinGet)
- Advanced Package Tool (APT)
- JSON
- Python `subprocess`, `shutil`, `logging`, and `platform` modules
- Python `unittest` framework

## Project Structure

```text
eSim-Tool-Manager/
│
├── manager/
│   ├── __init__.py
│   ├── action_logger.py
│   ├── dependency_checker.py
│   ├── installer.py
│   ├── tool_registry.py
│   ├── updater.py
│   └── version_checker.py
│
├── config/
│   └── tools.json
│
├── docs/
│   ├── design_document.md
│   └── testing.md
│
├── tests/
│   ├── test_action_logger.py
│   ├── test_installer.py
│   ├── test_updater.py
│   └── test_version_checker.py
│
├── main.py
├── README.md
└── requirement.txt
```

## Requirements

- Python 3.11 or later
- Windows 10/11 with WinGet, or Debian/Ubuntu-based Linux with APT
- Internet connection for package installation and updates

**Note:** Linux installation and update commands may require administrator privileges through `sudo`. Linux functionality has been tested using mocked commands; testing on a real Linux system is still required.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/bidishagarai5656-dotcom/eSim-Tool-Manager.git
cd eSim-Tool-Manager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux:**

```bash
source .venv/bin/activate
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

## Action Logging

Installation and update activities are recorded automatically in:

```text
logs/actions.log
```

The log records the action, tool name, status, timestamp, and details.

The logs directory is generated automatically when the application performs a logged action.

## Running Tests

Execute the following command from the project root:

```bash
python -m unittest discover -s tests -v
```

The project currently includes **23 unit tests** covering:

- Executable detection and version retrieval.
- Windows and Linux environment-variable path expansion.
- Minimum and maximum version compatibility.
- Installation success and cancellation.
- WinGet and APT installation handling.
- Update availability and update cancellation.
- WinGet and APT update handling.
- Successful and failed action logging.

Tests use mocks for external package-manager commands. They do not perform actual software installations or updates.

## Future Improvements

- Support for additional Linux distributions and package managers.
- Graphical user interface.
- More detailed installation and update history.
- Improved error handling and reporting.
- Automated testing on real Linux environments.
