
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(2)

username1 = driver.find_element(By.ID, "username")
print("Username field found using ID.")

username2 = driver.find_element(By.NAME, "username")
print("Username field found using NAME.")

username3 = driver.find_element(By.XPATH, "//input[@id='username']")
print("Username field found using XPATH.")

driver.quit()