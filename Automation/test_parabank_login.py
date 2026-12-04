from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from local_credentials import USERNAME, PASSWORD
import time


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