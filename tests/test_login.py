import os
from selenium import webdriver
import time
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from dotenv import load_dotenv
from utils.login_helper import perform_login
load_dotenv()

def test_login():
     # Install and open Chrome automatically
    driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    perform_login(driver)
      # Assertion — check dashboard url
    assert "dashboard" in driver.current_url.lower()
    driver.save_screenshot("login_success.png")

    driver.quit()