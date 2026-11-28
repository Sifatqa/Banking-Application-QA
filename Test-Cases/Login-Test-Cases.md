# Banking Application – Login Test Cases

## Test Module
User Authentication / Login

## Test Environment
- Browser: Google Chrome
- Testing Type: Manual Testing
- Application: Fictional Banking Application

## Test Data
- Valid username: testuser01
- Valid password: SamplePass123!
- Invalid username: wronguser
- Invalid password: WrongPass123!

## Test Cases

| Test Case ID | Test Scenario | Test Steps | Expected Result | Priority |
|---|---|---|---|---|
| TC_LOGIN_001 | Login with valid credentials | Enter valid username and password. Click Login. | User should successfully access the dashboard. | High |
| TC_LOGIN_002 | Login with invalid username | Enter invalid username and valid password. Click Login. | Appropriate error message should appear. | High |
| TC_LOGIN_003 | Login with invalid password | Enter valid username and invalid password. Click Login. | Login should be rejected with an appropriate error message. | High |
| TC_LOGIN_004 | Login with both fields blank | Leave username and password blank. Click Login. | Required-field validation should appear. | High |
| TC_LOGIN_005 | Login with username blank | Leave username blank and enter a password. Click Login. | Username validation should appear. | Medium |
| TC_LOGIN_006 | Login with password blank | Enter username and leave password blank. Click Login. | Password validation should appear. | Medium |
| TC_LOGIN_007 | Password masking | Enter a password in the password field. | Password characters should be masked. | Medium |
| TC_LOGIN_008 | Logout functionality | Log in and click Logout. | User should be logged out and returned to the login page. | High |

## Execution Status

Not Executed – These are planned test cases for a portfolio project.

## Notes
All application names, usernames and passwords in this document are fictional sample data.
