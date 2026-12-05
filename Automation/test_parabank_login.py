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

        # Verify that the application rejects the login
        error_message = wait.until(
            EC.visibility_of_element_located(
                (By.CLASS_NAME, "error")
            )
        )

        assert error_message.is_displayed()

        print("\nInvalid login correctly rejected.")
        print("Error message:", error_message.text)

    finally:
        driver.quit()