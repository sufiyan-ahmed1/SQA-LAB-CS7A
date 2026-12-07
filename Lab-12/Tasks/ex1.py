
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://www.google.com")
time.sleep(2)

driver.save_screenshot("google.png")
print("Google Screenshot Saved")

driver.get("https://www.wikipedia.org")
time.sleep(2)

driver.save_screenshot("wikipedia.png")
print("Wikipedia Screenshot Saved")

driver.get("https://www.python.org")
time.sleep(2)

driver.save_screenshot("python.png")
print("Python Screenshot Saved")

driver.quit()
