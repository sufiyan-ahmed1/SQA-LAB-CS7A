
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")
time.sleep(2)

text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Total Text Input Fields:", len(text_inputs))

for field in text_inputs:
    print("Name:", field.get_attribute("name"))
    print("ID:", field.get_attribute("id"))

time.sleep(5)
driver.quit()
