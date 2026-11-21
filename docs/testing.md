# Testing and Execution Report
## eSim Automated Tool Manager

**Project:** FOSSEE eSim Winter Internship 2026 – Task 5

---

## 1. Testing Environment

The application was developed and tested in the following environment:

| Component | Specification |
|---|---|
| Operating System | Windows 11 |
| Programming Language | Python 3.11.9 |
| Package Manager | WinGet |
| Code Editor | Visual Studio Code |
| Testing Framework | Python unittest |

The application also includes support for Debian/Ubuntu-based Linux distributions using APT. Linux functionality has been tested using mocked commands on Windows.

## 2. Unit Testing

The project uses Python's built-in `unittest` framework to test individual application components.

The test files are located in the `tests` directory.

### 2.1 Test Coverage

| Test Module | Test Cases | Testing Areas |
|---|---:|---|
| Version Checker | 10 | Executable detection, version retrieval, path expansion and version compatibility |
| Installer | 4 | WinGet and APT installation handling, success and cancellation |
| Updater | 7 | WinGet and APT update checking, available updates and cancellation |
| Action Logger | 2 | Successful and failed action logging |
| **Total** | **23** | |

### 2.2 Test Execution

Run the following command from the project root:

```powershell
python -m unittest discover -s tests -v
```

### 2.3 Test Results

The latest verified test execution produced the following results:

| Test Module | Total Tests | Passed |
|---|---:|---:|
| Version Checker | 10 | 10 |
| Installer | 4 | 4 |
| Updater | 7 | 7 |
| Action Logger | 2 | 2 |
| **Total** | **23** | **23** |

**Total test cases:** 23

**Passed:** 23

**Failed:** 0

**Execution status:** All 23 unit tests passed successfully.

The installer and updater unit tests use mocking to simulate external package-manager commands and user input. Therefore, these tests do not perform actual software installations or upgrades.

## 3. Dependency Verification Testing

The dependency checker was manually tested using the configured software tools on Windows 11.

### 3.1 Configured Dependencies

| Tool | Detected Version | Status |
|---|---|---|
| Git | 2.53.0.windows.1 | Installed and compatible |
| Python | 3.11.9 | Installed and compatible |
| KiCad | 10.0.8 | Installed and compatible |
| Ngspice | 47 | Installed and compatible |
| GHDL | 6.0.0 | Installed and compatible |

### 3.2 Dependency Verification Procedure

1. Start the application using `python main.py`.
2. Select option 4 (Check dependencies).
3. The application checks each configured executable.
4. The version checker retrieves the available version information.
5. The dependency checker validates the versions against configured requirements.
6. The application generates a dependency status report.

### 3.3 Observed Result

All five configured dependencies were successfully detected, and their versions satisfied the configured minimum version requirements.

The application displayed:

```text
All configured dependencies are installed and verified.
```

## 4. Installation Testing

The installation module was tested using unit tests with mocked external package-manager commands.

The tests cover:

- WinGet installation handling.
- APT installation handling.
- Successful installation responses.
- Installation cancellation.

The installation process includes package-manager availability checks, user confirmation, command execution and post-installation verification.

**Testing limitation:** The unit tests simulate installation operations. They do not install software on the actual system. The five configured tools were manually detected on the Windows development system, but this does not establish that fresh installations were performed by the prototype.

## 5. Update Testing

The update module was tested using unit tests and manual verification on Windows.

The application checks whether the package manager recognises the installed package before checking for available upgrades.

The update operation requires user confirmation before executing the upgrade command.

### 5.1 Manual Verification Results

| Tool | WinGet Recognition | Update Status |
|---|---|---|
| KiCad | Recognised | No update available |
| GHDL | Recognised | No update available |

Both tools were successfully recognised by WinGet during manual testing.

The application correctly reported that no updates were available and did not execute an unnecessary upgrade operation.

### 5.2 Automated Update Testing

Unit tests cover:

- WinGet package recognition.
- WinGet update availability.
- APT update availability checks.
- No-update scenarios.
- Update cancellation.
- Package recognition and package-manager handling.

External package-manager commands are mocked during unit testing. No actual software upgrades were performed as part of these tests.

## 6. Action Logging Testing

The action logging module was tested using two unit tests.

The tests verify that:

- Successful installation or update actions are recorded.
- Failed installation or update actions are recorded.

The application automatically generates the log file at:

```text
logs/actions.log
```

The log records the timestamp, action, tool name, status and additional details.

## 7. Error Handling Tests

The application incorporates handling for common error conditions:

- Executable not found.
- Version command failure.
- Invalid user selection.
- Installation cancellation.
- Update cancellation.
- Missing package manager.
- Unsupported operating systems.
- Unsupported installation methods.
- Invalid JSON configuration.
- Package not recognised during update checking.
- Package-manager command failures.
- Command execution timeouts during version checking.
- Invalid version requirements.
- Failed version verification.

The unit tests specifically verify several of these conditions, including missing executable detection, installation cancellation, package recognition and update cancellation.

## 8. Platform Testing Status

### 8.1 Windows

The application was manually executed on Windows 11.

The following operations were verified:

- Installed tool detection.
- Version retrieval.
- Version compatibility checking.
- Dependency verification.
- WinGet package recognition.
- Update availability checking for KiCad and GHDL.

### 8.2 Linux

The application includes platform-specific configuration and APT-based installation and update functionality for Debian/Ubuntu-based Linux distributions.

Linux-related functionality was tested using mocked package-manager commands on Windows.

**Actual execution on a Debian/Ubuntu-based Linux system has not yet been performed.**

## 9. Additional Validation

Apart from unit testing, the following validations were completed:

| Validation | Result |
|---|---|
| Python syntax compilation | Passed |
| JSON configuration validation | Passed |
| Git ignored-file verification | Passed |

The syntax compilation command was:

```powershell
python -m compileall -q main.py manager tests
```

The JSON configuration was validated using:

```powershell
python -m json.tool config/tools.json
```

## 10. Execution Instructions

### Step 1: Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux:**

```bash
source .venv/bin/activate
```

### Step 2: Run the application

```bash
python main.py
```

### Step 3: Run unit tests

```bash
python -m unittest discover -s tests -v
```

## 11. Conclusion

The testing process demonstrates that the eSim Automated Tool Manager can detect configured dependencies, retrieve software versions, validate version compatibility, check for available updates and generate dependency verification reports.

The prototype also includes package-manager-based installation and update functionality, platform-specific configuration and persistent action logging.

All 23 implemented unit tests passed successfully. Manual testing was completed on Windows 11, including dependency verification and update checking for KiCad and GHDL.

Linux functionality has been tested using mocked commands, with actual Linux environment testing remaining as a future validation step.

The testing results demonstrate the functionality of the current prototype and provide a foundation for further development and integration.