from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "alertButton").click()

time.sleep(2)

alert = driver.switch_to.alert

print("Alert Message:", alert.text)

alert.accept()

print("Alert Accepted")

time.sleep(2)
driver.quit()