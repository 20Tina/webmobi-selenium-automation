import os

def take_screenshot(driver, filename):
    folder = "screenshots"
    if not os.path.exists(folder):
        os.makedirs(folder)  # create folder if missing
    
    path = f"{folder}/{filename}.png"
    driver.save_screenshot(path)
    print(f"[Screenshot Saved] → {path}")
