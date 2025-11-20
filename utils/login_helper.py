import os
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def perform_login(driver):
    EMAIL = os.getenv("WEBMOBI_EMAIL")
    PASSWORD = os.getenv("WEBMOBI_PASSWORD")

    driver.get("https://events.webmobi.com/")
    driver.maximize_window()

    wait = WebDriverWait(driver, 20)

    # 1️⃣ Click homepage "Login" button
    login_button = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[text()='Login']"))
    )
    login_button.click()

    # 2️⃣ Wait for login form email field
    email_field = wait.until(
        EC.visibility_of_element_located((By.ID, "email"))
    )
    email_field.send_keys(EMAIL)

    driver.find_element(By.ID, "password").send_keys(PASSWORD)

    # 3️⃣ Click "Sign in" button
    sign_in_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[.='Sign in']"))
    )
    sign_in_btn.click()

    # 4️⃣ Wait for redirect to dashboard
    wait.until(
        EC.url_contains("dashboard")
    )

    time.sleep(2)
