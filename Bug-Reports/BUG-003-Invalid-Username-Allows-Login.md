# BUG-003: Invalid Username Allows Successful Login



**Project:** Banking Application QA

**Application:** ParaBank

**Module:** Login / Authentication

**Severity:** High â€” proposed, pending investigation

**Priority:** High â€” proposed

**Status:** Open

**Test Type:** Negative Testing / Authentication Validation



## Description

The application redirects the user to the Accounts Overview page when an invalid username is entered with the configured password.



## Preconditions

- ParaBank login page is accessible.

- An intentionally invalid username is available for testing.

- The configured password is entered.



## Steps to Reproduce

1. Open the ParaBank login page.

2. Enter username `WrongUsername123`.

3. Enter the configured password.

4. Click the Log In button.

5. Observe the resulting page and URL.



## Expected Result

The application should reject the login attempt and display an appropriate authentication error message.



## Actual Result

The application redirects to `overview.htm` and displays the Accounts Overview page.



## Evidence

Automated test: `test_parabank_invalid_username`



Pytest result: FAILED



Assertion message: Invalid username was accepted and the user reached Accounts Overview.



## Notes

This behaviour requires further investigation against the public ParaBank demo environment. It should not be treated as a confirmed security vulnerability until independently validated.
