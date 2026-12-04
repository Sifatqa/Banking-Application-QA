# Banking Application – Manual & Automation QA Testing Project

## Project Overview

This repository is a Software Quality Assurance (QA) portfolio project demonstrating practical knowledge of manual testing and test automation using a banking application.

The project initially started as a fictional online banking application testing exercise. It has since been extended to include hands-on testing of the publicly available ParaBank demo banking application.

The project demonstrates test planning, test case design, defect documentation, test execution, browser automation, and test reporting.

## Project Objectives

- Demonstrate manual software testing knowledge and practical QA skills.
- Design positive and negative test scenarios.
- Prepare structured test cases and test documentation.
- Perform functional testing of banking application features.
- Develop automated browser tests using Python and Selenium WebDriver.
- Execute automated tests using Pytest.
- Generate HTML test execution reports.
- Manage QA project documentation and source code using Git and GitHub.

## Applications Under Test

### 1. Fictional Banking Application

A hypothetical online banking application used for manual QA documentation and test design.

Modules covered:

- User Login and Authentication
- Account Dashboard
- Account Balance
- Fund Transfer
- Transaction History
- Logout Functionality

**Disclaimer:** This application is fictional. Its sample test scenarios and defect reports are illustrative and are not evidence of testing against a real application.

### 2. ParaBank Demo Banking Application

**Application:** ParaBank by Parasoft

**Website:** https://parabank.parasoft.com/parabank/index.htm

ParaBank is a publicly available demo banking application used for practical manual testing and Selenium automation exercises.

Testing scope:

- Homepage verification
- Login page validation
- Username and password field validation
- Valid customer login
- Invalid login credentials
- Login error message validation
- Account overview verification

Testing will be expanded as additional scenarios are automated.

## Repository Structure

```text
Banking-Application-QA/
│
├── Test-Plan/
│   └── Test-Plan.md
│
├── Test-Cases/
│   ├── Login-Test-Cases.md
│   ├── Registration-Test-Cases.md
│   ├── Payment-Test-Cases.md
│   └── ParaBank-Login-Test-Cases.md
│
├── Bug-Reports/
│   └── BUG-001-Login-Error-Message.md
│
├── Test-Execution/
│   └── Test-Execution-Report.md
│
├── Automation/
│   ├── test_login.py
│   └── test_parabank_login.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The structure represents the project files, including the ParaBank automation work. Additional reports and test scripts may be added as the project develops.*

## Testing Types

- Functional Testing
- Positive Testing
- Negative Testing
- Regression Testing
- Smoke Testing
- UI Validation
- Login and Authentication Testing
- Browser Automation Testing

## Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python | Automation programming |
| Selenium WebDriver | Browser automation |
| Pytest | Automated test execution |
| Pytest HTML | HTML test reporting |
| Chrome | Browser under test |
| ChromeDriver | Chrome browser automation driver |
| Git | Version control |
| GitHub | Source code and project management |
| Markdown | QA documentation |

## Automation Testing

Python-based Selenium automation is being developed for the ParaBank demo application.

### Current Automated Test

**Test file:** `Automation/test_parabank_login.py`

Current test coverage:

1. Launch ParaBank in Chrome.
2. Verify the page title.
3. Locate the username field.
4. Locate the password field.
5. Verify that both login fields are displayed.

### Latest Test Execution Result

```text
Platform: Windows 11
Python: 3.14.10
Pytest: 9.2.0
Selenium: 4.54.0

Test: test_parabank_homepage_loads

Result: PASSED

1 passed in 6.61s
```

This test was successfully executed using Selenium WebDriver and ChromeDriver.

**Important:** The current passing test validates the ParaBank homepage and login form elements. It does not yet demonstrate successful automated customer authentication.

### Planned Automation Scenarios

- Valid customer login
- Invalid password
- Empty username and password
- Login error message verification
- Account overview page verification

## Test Reporting

Pytest HTML reporting is configured through the `pytest-html` plugin.

Example command:

```bash
python -m pytest -v Automation/test_parabank_login.py --html=Automation/parabank-test-report.html --self-contained-html
```

The command executes the automated test and generates an HTML report.

## Installation and Execution

### Prerequisites

- Python 3.x
- Google Chrome
- Compatible ChromeDriver
- Git

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Execute Automated Tests

```bash
python -m pytest -v Automation/
```

### Generate HTML Report

```bash
python -m pytest -v Automation/ --html=Automation/parabank-test-report.html --self-contained-html
```

## Project Status

**Manual QA Documentation**
- Initial test planning completed.
- Manual test cases prepared.
- Sample defect documentation prepared.
- Test execution reporting template prepared.

**ParaBank Testing**
- Demo application accessed successfully.
- Demo customer account registered and login manually verified.
- Selenium and ChromeDriver configured.
- Homepage and login form element automation test successfully executed.
- Automated customer login scenarios are planned next.

## Important Disclaimer

This is an educational QA portfolio project.

The fictional banking application documentation contains hypothetical test scenarios and sample defects.

ParaBank is a publicly available demo application used for practical testing exercises. Automated test results are reported only for scenarios that have actually been executed.

Only fictional demo account information should be used. No real banking credentials, customer information, or confidential employer data should be included in this repository.

## Author

**Software Quality Assurance (QA) Portfolio Project**

GitHub Repository: https://github.com/Sifatqa/Banking-Application-QA