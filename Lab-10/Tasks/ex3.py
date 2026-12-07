from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "promtButton").click()

time.sleep(2)

alert = driver.switch_to.alert

print("Alert Message:", alert.text)

name = "Sufiyan Ahmed"
alert.send_keys(name)

alert.accept()

time.sleep(2)

result = driver.find_element(By.ID, "promptResult")

print("Response:", result.text)

if name in result.text:
    print("Verification Successful")
else:
    print("Verification Failed")

time.sleep(2)
driver.quit()
