from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

def test_parabank_homepage_loads():

    service = Service(r"C:\WebDriver\chromedriver.exe")
    driver = webdriver.Chrome(service=service)

    try:
        driver.get("https://parabank.parasoft.com/parabank/index.htm")

        assert "ParaBank" in driver.title

        username = driver.find_element(By.NAME, "username")
        password = driver.find_element(By.NAME, "password")

        assert username.is_displayed()
        assert password.is_displayed()

    finally:
        driver.quit()