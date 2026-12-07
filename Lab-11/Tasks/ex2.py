
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

driver.maximize_window()


driver.get("https://demoqa.com/dynamic-properties")

driver.implicitly_wait(10)

start_time = time.perf_counter()

button1 = driver.find_element(By.ID, "visibleAfter")

end_time = time.perf_counter()

implicit_time = end_time - start_time

print("Implicit Wait Time:", round(implicit_time, 2), "seconds")


driver.implicitly_wait(0)

driver.refresh()

start_time = time.perf_counter()

wait = WebDriverWait(driver, 10)

button2 = wait.until(
    EC.presence_of_element_located((By.ID, "visibleAfter"))
)

end_time = time.perf_counter()

explicit_time = end_time - start_time

print("Explicit Wait Time:", round(explicit_time, 2), "seconds")


print("\n----- WAIT COMPARISON -----")

print("Implicit Wait:", round(implicit_time, 2), "seconds")
print("Explicit Wait:", round(explicit_time, 2), "seconds")

driver.quit()
