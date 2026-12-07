
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/dynamic-properties")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

button1 = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

button1.click()
print("Enable After Button Clicked")

button2 = wait.until(
    EC.element_to_be_clickable((By.ID, "colorChange"))
)

button2.click()
print("Color Change Button Clicked")

button3 = wait.until(
    EC.element_to_be_clickable((By.ID, "visibleAfter"))
)

button3.click()
print("Visible After Button Clicked")

time.sleep(2)

driver.quit()
