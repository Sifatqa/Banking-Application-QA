# Banking Application – Test Execution Report



## 1. Execution Overview



| Field | Details |

|---|---|

| Project | Banking Application QA Portfolio |

| Application Under Test | ParaBank |

| Test Module | Login / Authentication |

| Test Type | Automated Functional Testing |

| Automation Tool | Selenium WebDriver |

| Test Framework | Pytest |

| Programming Language | Python 3.14.10 |

| Operating System | Windows 11 |

| Browser | Google Chrome |

| Tester | Portfolio Demonstration |

| Execution Status | Executed |

| Total Automated Tests | 6 |



## 2. Test Execution Results



| Test Case ID | Test Scenario | Expected Result | Actual Result | Status |

|---|---|---|---|---|

| TC_LOGIN_001 | Valid credentials | User should reach Accounts Overview | Accounts Overview displayed | PASS |

| TC_LOGIN_002 | Invalid username | Login should be rejected | Redirected to Accounts Overview | FAIL |

| TC_LOGIN_003 | Invalid password | Login should be rejected | Redirected to Accounts Overview | FAIL |

| TC_LOGIN_004 | Both fields blank | Login should be rejected | Login was not successful | PASS |

| TC_LOGIN_005 | Username blank | Login should be rejected | Login was not successful | PASS |

| TC_LOGIN_006 | Password blank | Login should be rejected | Login was not successful | PASS |



## 3. Execution Summary



| Result | Count |

|---|---:|

| Total Test Cases | 6 |

| Passed | 4 |

| Failed | 2 |

| Blocked | 0 |

| Not Executed | 0 |



**Pass Rate:** 66.67%



**Fail Rate:** 33.33%



## 4. Defect References



### BUG-002: Invalid Password Allows Successful Login



- Related Test Case: TC_LOGIN_003

- Observed Behaviour: The application redirected to Accounts Overview after an incorrect password was entered.

- Status: Open – requires further investigation.



### BUG-003: Invalid Username Allows Successful Login



- Related Test Case: TC_LOGIN_002

- Observed Behaviour: The application redirected to Accounts Overview after an invalid username was entered.

- Status: Open – requires further investigation.



## 5. Conclusion



Six automated login test scenarios were executed against the public ParaBank demonstration application using Selenium WebDriver and Pytest.



Four tests passed and two tests failed.



The failed tests indicate unexpected authentication behaviour when invalid usernames or passwords are supplied. These observations require further investigation to establish whether they represent application defects or behaviour specific to the public demonstration environment.



The three empty-credential scenarios were successfully rejected by the application.



## 6. Limitations and Notes



- Testing was performed against the publicly accessible ParaBank demonstration environment, not a production banking system.

- Results represent the behaviour observed during this execution.

- Authentication-related findings have not been independently validated as security vulnerabilities.

- Password masking and logout functionality have not been included in this automated execution.

- This report documents actual portfolio testing activity and should not be interpreted as professional production-system testing.
