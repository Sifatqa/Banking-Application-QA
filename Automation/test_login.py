
import pytest


@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("validuser", "Valid@123", True),
        ("validuser", "Wrong@123", False),
        ("", "Valid@123", False),
        ("validuser", "", False),
        ("", "", False),
    ]
)
def test_login_validation(username, password, expected):

    # Simulated login validation
    if username == "validuser" and password == "Valid@123":
        actual_result = True
    else:
        actual_result = False

    assert actual_result == expected
