from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Replace these with your actual Facebook credentials
EMAIL = "your_email@example.com"
PASSWORD = "your_password"

driver = webdriver.Chrome()  # Make sure chromedriver is installed and in PATH
driver.get("https://facebook.com/")

time.sleep(2)  # Wait for page to load

email_input = driver.find_element(By.ID, "email")
password_input = driver.find_element(By.ID, "pass")

email_input.send_keys(EMAIL)
password_input.send_keys(PASSWORD)
password_input.send_keys(Keys.RETURN)

# Optional: wait to see the result
time.sleep(5)
driver.quit()