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

## 2. Unit Testing

The project uses Python's built-in `unittest` framework to test individual application components.

The test files are located in the `tests` directory.

### 2.1 Test Cases

| Test Case | Module | Expected Result |
|---|---|---|
| test_tool_not_found | Version Checker | Reports executable as not found |
| test_version_detected | Version Checker | Retrieves the correct version |
| test_install_cancelled | Installer | Cancels installation when the user selects No |
| test_install_success | Installer | Reports successful installation and verification |
| test_no_update_available | Updater | Reports that no update is available |
| test_update_available | Updater | Detects an available update |
| test_package_not_recognised | Updater | Reports when WinGet does not recognise the package |
| test_update_cancelled | Updater | Cancels the update when the user selects No |

### 2.2 Test Execution

Run the following command from the project root:

```powershell
python -m unittest discover -s tests -v
```

### 2.3 Test Results

The latest test execution produced the following results:

| Test Module | Total Tests | Passed |
|---|---:|---:|
| Version Checker | 2 | 2 |
| Installer | 2 | 2 |
| Updater | 4 | 4 |
| **Total** | **8** | **8** |

**Total test cases:** 8

**Passed:** 8

**Failed:** 0

**Execution status:** All eight unit tests passed successfully.

The installer and updater unit tests use mocking to simulate external commands and user input. Therefore, these tests do not perform actual software installations or upgrades.

## 3. Dependency Verification Testing

The dependency checker was tested using the configured software tools.

### 3.1 Configured Dependencies

| Tool | Detected Version | Status |
|---|---|---|
| Git | 2.53.0.windows.1 | Installed |
| Python | 3.11.9 | Installed |
| KiCad | 10.0.8 | Installed |
| Ngspice | 47 | Installed |
| GHDL | 6.0.0 | Installed |

### 3.2 Dependency Verification Procedure

1. Start the application using `python main.py`.
2. Select option 4 (Check dependencies).
3. The application checks each configured executable.
4. The version checker retrieves the available version information.
5. The dependency checker generates a status report.

### 3.3 Observed Result

All five configured dependencies were successfully detected, and their versions were retrieved.

The application displayed:

```text
All configured dependencies are installed and verified.
```

## 4. Installation Testing

The installation module was tested using Windows Package Manager (WinGet).

### Installation Procedure

1. Start the application.
2. Select option 2 (Install a tool).
3. Select a supported tool.
4. Confirm the installation request.
5. The application executes the WinGet installation command.
6. The version checker verifies the installation.

KiCad was successfully installed using WinGet, and its installed version, 10.0.8, was verified.

GHDL was also installed through WinGet, and its executable was detected using the configured installation path.

**Note:** Unit tests for successful installation use mocked external commands. Actual installation and executable detection were separately verified on the development system.

## 5. Update Testing

The update module was tested using WinGet's package-listing and upgrade-checking functionality.

The application checks whether WinGet recognises the installed package before checking for available upgrades.

The update operation requires user confirmation before executing the upgrade command.

### 5.1 Manual Verification Results

| Tool | WinGet Recognition | Update Status |
|---|---|---|
| KiCad | Recognised | No update currently available |
| GHDL | Recognised | No update currently available |

Both tools were successfully recognised by WinGet during manual testing.

The application correctly reported that no updates were currently available and did not execute an unnecessary upgrade operation.

## 6. Error Handling Tests

The application incorporates handling for common error conditions:

- Executable not found.
- Version command failure.
- Invalid user selection.
- Installation cancellation.
- Missing WinGet.
- Unsupported installation method.
- Installation timeout.
- Invalid JSON configuration.
- Package not recognised by WinGet.
- Update command failure.

The unit tests specifically verify missing executable detection, installation cancellation, package recognition and update cancellation.

## 7. Execution Instructions

### Step 1: Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 2: Run the application

```powershell
python main.py
```

### Step 3: Run unit tests

```powershell
python -m unittest discover -s tests -v
```

## 8. Conclusion

The testing process demonstrates that the eSim Automated Tool Manager can detect configured dependencies, retrieve software versions, perform supported installation operations, check for available updates and generate dependency verification reports.

All eight implemented unit tests passed successfully.

The prototype was also manually tested with five configured software dependencies and the update-checking functionality for KiCad and GHDL on Windows 11.

The testing results demonstrate the functionality of the current prototype and provide a foundation for further development and integration.