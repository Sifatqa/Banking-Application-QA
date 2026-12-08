# Banking Application – Manual & Automation QA Testing Project

## 1. Project Overview

This repository is a Software Quality Assurance (QA) portfolio project demonstrating practical knowledge of manual testing, test documentation, defect reporting, and browser automation.

The project initially started as a fictional online banking application testing exercise. It has since been extended to include hands-on testing of the publicly available ParaBank demo banking application.

The project demonstrates:

- Test planning and test case design
- Positive and negative testing
- Functional testing
- Defect identification and documentation
- Automated browser testing
- Test execution and reporting
- Version control using Git and GitHub

## 2. Project Objectives

- Demonstrate practical software testing knowledge.
- Design positive and negative test scenarios.
- Prepare structured test plans and test cases.
- Execute functional tests against a demo banking application.
- Develop automated browser tests using Python and Selenium WebDriver.
- Execute automated tests using Pytest.
- Generate HTML test execution reports.
- Document defects and test results.
- Maintain QA documentation and automation scripts using Git and GitHub.

## 3. Applications Under Test

### 3.1 Fictional Banking Application

A hypothetical online banking application used for manual QA documentation and test design.

Modules covered:

- User Login and Authentication
- Account Dashboard
- Account Balance
- Fund Transfer
- Transaction History
- Logout Functionality

**Disclaimer:** This application is fictional. Its sample test scenarios and defect reports are illustrative and are not evidence of testing against a real application.

### 3.2 ParaBank Demo Banking Application

**Application:** ParaBank by Parasoft

**Website:** https://parabank.parasoft.com/parabank/index.htm

ParaBank is a publicly available demo banking application used for practical testing and Selenium automation exercises.

Current testing scope:

- Homepage and login page verification
- Valid customer login
- Invalid username validation
- Invalid password validation
- Empty username validation
- Empty password validation
- Empty username and password validation
- Accounts Overview verification
- Authentication behaviour

## 4. Repository Structure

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
│   ├── BUG-001-Login-Error-Message.md
│   ├── BUG-002-Invalid-Password-Allows-Login.md
│   └── BUG-003-Invalid-Username-Allows-Login.md
│
├── Test-Execution/
│   └── Test-Execution-Report.md
│
├── Automation/
│   ├── test_login.py
│   ├── test_parabank_login.py
│   └── parabank-login-report.html
│
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The structure reflects the project files and current testing work. Confirm filenames before adding or removing files.*

## 5. Testing Types

- Functional Testing
- Positive Testing
- Negative Testing
- Smoke Testing
- UI Validation
- Login and Authentication Testing
- Browser Automation Testing

## 6. Tools and Technologies

| Tool / Technology | Purpose |
|---|---|
| Python 3.14.10 | Automation programming |
| Selenium WebDriver | Browser automation |
| Pytest 9.2.0 | Automated test execution |
| pytest-html | HTML test reporting |
| Google Chrome | Browser under test |
| ChromeDriver | Browser automation driver |
| Git | Version control |
| GitHub | Source code management |
| Markdown | QA documentation |

## 7. Automation Testing

Python-based Selenium automation is implemented for the ParaBank demo application.

**Test file:** `Automation/test_parabank_login.py`

### Automated Test Coverage

| Test Scenario | Expected Behaviour | Latest Result |
|---|---|---|
| Valid username and password | Successful login | PASS |
| Invalid username | Reject login | FAIL |
| Invalid password | Reject login | FAIL |
| Empty username | Reject login | PASS |
| Empty password | Reject login | PASS |
| Both fields empty | Reject login | PASS |

### Latest Consolidated Execution Results

**Execution environment:**
- Operating System: Windows 11
- Python: 3.14.10
- Pytest: 9.2.0
- Browser: Google Chrome
- Automation: Selenium WebDriver

| Execution Metric | Result |
|---|---:|
| Total Tests | 6 |
| Passed | 4 |
| Failed | 2 |
| Blocked | 0 |
| Pass Rate | 66.67% |

### Defect Documentation

Two unexpected authentication behaviours were observed during testing:

**BUG-002: Invalid Password Allows Successful Login**
- Incorrect password resulted in redirection to Accounts Overview.
- Related test: `test_parabank_invalid_password`.

**BUG-003: Invalid Username Allows Successful Login**
- Invalid username resulted in redirection to Accounts Overview.
- Related test: `test_parabank_invalid_username`.

Both findings require further investigation against the public ParaBank demo environment before being classified as confirmed security defects.

### HTML Test Reporting

An HTML test execution report can be generated using:

```bash
python -m pytest -v Automation/test_parabank_login.py --html=Automation/parabank-test-report.html --self-contained-html
```

## 8. Installation and Execution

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
python -m pytest -v Automation/test_parabank_login.py
```

### Generate HTML Report

```bash
python -m pytest -v Automation/test_parabank_login.py --html=Automation/parabank-test-report.html --self-contained-html
```

## 9. Project Status

**Manual QA Documentation**
- Test planning completed.
- Manual test cases prepared.
- Sample defect documentation prepared.
- Test execution report updated with actual automation results.

**ParaBank Automation**
- Demo application accessed successfully.
- Selenium WebDriver and ChromeDriver configured.
- Six login automation scenarios implemented and executed.
- Four automated tests passed.
- Two authentication tests failed and were documented for investigation.
- HTML test reporting configured.

## 10. Limitations and Disclaimer

This is an educational QA portfolio project.

The fictional banking application documentation contains hypothetical test scenarios and illustrative defects.

ParaBank is a publicly available demo application, not a production banking system. Test results represent observed behaviour during the recorded execution and should not be interpreted as evidence of a confirmed security vulnerability.

Only fictional demo account information should be used. Never include real banking credentials, customer information, session cookies, or confidential employer data in this repository.

## Author

**Software Quality Assurance (QA) Portfolio Project**

GitHub Repository: https://github.com/Sifatqa/Banking-Application-QA
