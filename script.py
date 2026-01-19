import os
import time
from datetime import datetime
import pytz
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import NoSuchElementException
from PIL import Image

# --- Configuration ---
TIMEZONE = pytz.timezone("US/Pacific")
BASE_DIR = "daily_integral_screenshots"

URLS = {
    "beginner": "https://dailyintegral.com/play/beginner",
    "easy": "https://dailyintegral.com/play/easy",
    "medium": "https://dailyintegral.com/play/medium",
    "hard": "https://dailyintegral.com/play/hard",
}

for level in URLS:
    os.makedirs(os.path.join(BASE_DIR, level), exist_ok=True)

chrome_options = Options()
chrome_options.add_argument("--headless=new")
chrome_options.add_argument("--disable-gpu")
chrome_options.add_argument("--window-size=700,938")

CROP_BOX = (35, 220, 665, 355)
POPUP_BUTTON_XPATH = "//button[@aria-label='Close']"

CHECK_INTERVAL_SECONDS = 60 * 60  # 1 hour


def save_screenshot_if_missing(level, url, date_str):
    """Save screenshot if today's file doesn't exist yet."""
    filepath = os.path.join(BASE_DIR, level, f"{date_str}.png")
    if os.path.exists(filepath):
        return False  # already exists, nothing to do

    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.get(url)
        time.sleep(2)

        # close popup if present
        try:
            button = driver.find_element("xpath", POPUP_BUTTON_XPATH)
            button.click()
            time.sleep(1)
        except NoSuchElementException:
            pass

        # full screenshot
        full_path = os.path.join(BASE_DIR, level, f"{date_str}_full.png")
        driver.save_screenshot(full_path)

        # crop
        image = Image.open(full_path)
        cropped = image.crop(CROP_BOX)
        cropped.save(filepath)

        driver.quit()
        print(f"Saved {level} for {date_str}")
        return True

    except Exception as e:
        print(f"Error saving {level}: {e}")
        return False


def check_and_capture_all():
    """Check all levels and save screenshots if missing."""
    now = datetime.now(TIMEZONE)
    date_str = now.strftime("%Y-%m-%d")
    for level, url in URLS.items():
        save_screenshot_if_missing(level, url, date_str)


print("Daily Integral hourly checker started...")
while True:
    check_and_capture_all()
    time.sleep(CHECK_INTERVAL_SECONDS)

