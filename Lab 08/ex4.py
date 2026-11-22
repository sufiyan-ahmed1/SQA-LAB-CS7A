
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")
time.sleep(2)

xpath = "//table[@id='customers']/tbody/tr[3]/td[2]"
cell = driver.find_element(By.XPATH, xpath)

print("Located Cell Text:", cell.text)

time.sleep(5)
driver.quit()
