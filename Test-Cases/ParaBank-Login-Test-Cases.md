

\# ParaBank – Login Test Cases



Application Under Test: ParaBank

Environment: Demo Website

Module: Customer Login

Testing Type: Functional Testing



\## TC-PB-LOGIN-001: Valid Customer Login



\*\*Objective:\*\* Verify that a registered customer can log in successfully.



\*\*Precondition:\*\* Customer account is registered.



\*\*Test Steps:\*\*

1\. Open the ParaBank homepage.

2\. Enter a valid username.

3\. Enter the corresponding password.

4\. Click Login.



\*\*Expected Result:\*\*

\- Login should be successful.

\- Customer should be redirected to the account overview page.

\- Account information should be displayed.



\*\*Actual Result:\*\* To be recorded during execution.



\*\*Status:\*\* Not Executed



\---



\## TC-PB-LOGIN-002: Invalid Password



\*\*Objective:\*\* Verify that login is rejected with an incorrect password.



\*\*Test Steps:\*\*

1\. Open the ParaBank homepage.

2\. Enter a valid username.

3\. Enter an incorrect password.

4\. Click Login.



\*\*Expected Result:\*\*

\- Login should be rejected.

\- An appropriate error message should appear.



\*\*Status:\*\* Not Executed



\---



\## TC-PB-LOGIN-003: Empty Credentials



\*\*Objective:\*\* Verify login behaviour when both fields are empty.



\*\*Test Steps:\*\*

1\. Open the ParaBank homepage.

2\. Leave username and password empty.

3\. Click Login.



\*\*Expected Result:\*\*

\- The application should not authenticate the customer.

\- Appropriate validation should be displayed.



\*\*Status:\*\* Not Executed



