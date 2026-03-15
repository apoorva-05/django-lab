from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("http://127.0.0.1:8000")

# Test note creation
title = driver.find_element(By.NAME, "title")
content = driver.find_element(By.NAME, "content")

title.send_keys("Test Note Selenium")
content.send_keys("This description is more than ten characters")

driver.find_element(By.TAG_NAME, "button").click()

time.sleep(2)

# Test error for short description
title = driver.find_element(By.NAME, "title")
content = driver.find_element(By.NAME, "content")

title.send_keys("Short Test")
content.send_keys("short")

driver.find_element(By.TAG_NAME, "button").click()

time.sleep(2)

driver.quit()