import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from local_credentials import USERNAME, PASSWORD



def test_parabank_valid_login():

    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        # Open ParaBank
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        # Enter username and password
        driver.find_element(By.NAME, "username").send_keys(USERNAME)
        driver.find_element(By.NAME, "password").send_keys(PASSWORD)

        # Click Login
        driver.find_element(By.XPATH, "//input[@value='Log In']").click()

        # Wait for page response
        time.sleep(3)

        # Verify successful login
        assert "Accounts Overview" in driver.page_source

        print("Valid login test passed successfully.")

    finally:
        driver.quit()



def test_parabank_invalid_password():
    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait = WebDriverWait(driver, 15)

        username = wait.until(
            EC.visibility_of_element_located((By.NAME, "username"))
        )
        password = driver.find_element(By.NAME, "password")

        username.send_keys(USERNAME)
        password.send_keys("WrongPassword123")

        driver.find_element(
            By.XPATH, "//input[@value='Log In']"
        ).click()

        # Authentication must reject the incorrect password.
        assert "overview.htm" not in driver.current_url, (
            "Authentication failure: incorrect password was accepted "
            "and the user reached Accounts Overview."
        )

        error_message = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "error"))
        )

        assert error_message.is_displayed(), (
            "Expected an authentication error message."
        )

    finally:
        driver.quit()


def test_parabank_invalid_username():
    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait = WebDriverWait(driver, 15)

        username = wait.until(
            EC.visibility_of_element_located((By.NAME, "username"))
        )
        password = driver.find_element(By.NAME, "password")

        username.send_keys("WrongUsername123")
        password.send_keys(PASSWORD)

        driver.find_element(
            By.XPATH, "//input[@value='Log In']"
        ).click()

        assert "overview.htm" not in driver.current_url, (
            "Authentication failure: invalid username was accepted "
            "and the user reached Accounts Overview."
        )

        error_message = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "error"))
        )

        assert error_message.is_displayed(), (
            "Expected an authentication error message."
        )

    finally:
        driver.quit()


def test_parabank_empty_username():
    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait = WebDriverWait(driver, 15)

        password = wait.until(
            EC.visibility_of_element_located((By.NAME, "password"))
        )

        # Leave username empty and enter a valid password.
        password.send_keys(PASSWORD)

        driver.find_element(
            By.XPATH, "//input[@value='Log In']"
        ).click()

        assert "overview.htm" not in driver.current_url, (
            "Authentication failure: login succeeded with an empty username."
        )

        error_message = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "error"))
        )

        assert error_message.is_displayed(), (
            "Expected an authentication error message."
        )

    finally:
        driver.quit()


def test_parabank_empty_password():
    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        wait = WebDriverWait(driver, 15)

        username = wait.until(
            EC.visibility_of_element_located((By.NAME, "username"))
        )

        # Enter valid username and leave password empty.
        username.send_keys(USERNAME)

        driver.find_element(
            By.XPATH, "//input[@value='Log In']"
        ).click()

        assert "overview.htm" not in driver.current_url, (
            "Authentication failure: login succeeded with an empty password."
        )

        error_message = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "error"))
        )

        assert error_message.is_displayed(), (
            "Expected an authentication error message."
        )

    finally:
        driver.quit()


def test_parabank_empty_username_and_password():
    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        driver.find_element(
            By.XPATH, "//input[@value='Log In']"
        ).click()

        assert "overview.htm" not in driver.current_url, (
            "Authentication failure: login succeeded with empty credentials."
        )

        wait = WebDriverWait(driver, 15)

        error_message = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "error"))
        )

        assert error_message.is_displayed(), (
            "Expected an authentication error message."
        )

    finally:
        driver.quit()
