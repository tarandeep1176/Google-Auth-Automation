from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.common.exceptions import TimeoutException

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

driver.get("https://zenmonk-apps.zenmonk.tech/quality/survey-building-app-develop/surveys")
driver.maximize_window()
main_window = driver.current_window_handle

google_sign_in_button = "button[type='button']"
email_input = "//input[@type='email']"
email_next_button = "//span[text()='Next']"
password_input = "//input[@type='password']"
password_next_button = "//span[text()='Next']"

google_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, google_sign_in_button)))
google_btn.click()

wait.until(lambda d: len(d.window_handles) > 1)

for window in driver.window_handles:
    if window != main_window:
        driver.switch_to.window(window)
        break

email_input_elem = wait.until(EC.visibility_of_element_located((By.XPATH, email_input)))
email_input_elem.send_keys("zenmonk-admin-apps-user@zenmonk.tech")
driver.find_element(By.XPATH, email_next_button).click()

password_input_elem = wait.until(EC.visibility_of_element_located((By.XPATH, password_input)))
password_input_elem.send_keys("tU1XKchA7W1T6W2")
driver.find_element(By.XPATH, password_next_button).click()

driver.switch_to.window(main_window)


EC.visibility_of_element_located((By.XPATH, "//span[text()='Surveys list']"))
print("Surveys list page opened!")