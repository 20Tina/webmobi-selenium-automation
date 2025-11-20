import os
import time
from dotenv import load_dotenv
load_dotenv()

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from utils.screenshot_helper import take_screenshot
from utils.login_helper import perform_login


def test_create_event():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 20)

    try:
        # 1️⃣ LOGIN
        perform_login(driver)
        time.sleep(2)

        # 2️⃣ CLICK "CREATE EVENT" IN SIDEBAR
        create_event_btn = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[span[text()='Create Event']]"))
        )
        create_event_btn.click()
        time.sleep(2)

        # 3️⃣ CLICK ANY AI EVENT TEMPLATE (REQUIRED!!)
        event_template = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//button[contains(@class,'rounded-xl')])[1]")
            )
        )

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", event_template)
        event_template.click()
        time.sleep(1)

        # 4️⃣ FIND DESCRIPTION TEXT AREA
        description_box = wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//textarea[@placeholder='Describe your event...']")
            )
        )

        description_text = "This event was created using Selenium automation script."

        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", description_box)
        description_box.click()

        for char in description_text:
            description_box.send_keys(char)
            time.sleep(0.02)

        description_box.send_keys(Keys.TAB)
        time.sleep(1)

        # 5️⃣ WAIT FOR SEND BUTTON TO ENABLE
        send_btn = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[not(@disabled)]//*[name()='svg' and contains(@class,'lucide-send')]/parent::button")
            )
        )

        # Click via JS (more reliable)
        driver.execute_script("arguments[0].click();", send_btn)
        time.sleep(3)

        # 6️⃣ VERIFY EVENT APPEARS IN "My Events"
        driver.get("https://events.webmobi.com/dashboard/events")
        time.sleep(2)

        # Look for description text (AI-generated events don’t always use a title)
        event_found = driver.find_elements(
            By.XPATH, "//*[contains(text(),'Selenium automation')]"
        )

        assert len(event_found) > 0, "❌ Event not created!"

        print("\n✅ Event created successfully!")
        take_screenshot(driver, "event_created")

    finally:
        driver.quit()


if __name__ == "__main__":
    test_create_event()
