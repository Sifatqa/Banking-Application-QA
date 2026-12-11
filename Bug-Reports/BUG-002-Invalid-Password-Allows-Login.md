# BUG-002: Invalid Password Allows Successful Login



**Project:** Banking Application QA

**Application:** ParaBank

**Module:** Login / Authentication

**Severity:** High â€” proposed, pending investigation

**Priority:** High â€” proposed

**Status:** Open

**Test Type:** Negative Testing / Authentication Validation



## Description

The application redirects the user to the Accounts Overview page even when an incorrect password is entered with the username `testdemo`.



## Preconditions

- ParaBank login page is accessible.

- A username is entered.

- An intentionally incorrect password is supplied.



## Steps to Reproduce

1. Open the ParaBank login page.

2. Enter username `testdemo`.

3. Enter an incorrect password: `WrongPassword123`.

4. Click the Log In button.

5. Observe the resulting page and URL.



## Expected Result

The application should reject the login attempt, keep the user unauthenticated, and display an appropriate authentication error message.



## Actual Result

The application redirects to `overview.htm` and displays the Accounts Overview page.



## Evidence

Automated test: `test_parabank_invalid_password`



Pytest result: FAILED



Assertion message: Incorrect password was accepted and the user reached Accounts Overview.



## Notes

This behaviour requires further investigation against the public ParaBank demo environment before it can be classified as a confirmed security defect.
