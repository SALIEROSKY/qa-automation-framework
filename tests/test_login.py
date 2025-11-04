# tests/test_login.py
from selenium.webdriver.common.by import By
import time

def test_login_success(driver):
    driver.get("http://127.0.0.1:5500/webapp/login.html")

    driver.find_element(By.ID, "username").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("1234")
    driver.find_element(By.ID, "login-btn").click()

    time.sleep(1)
    assert "dashboard" in driver.current_url, "No redirigió al dashboard correctamente"

def test_login_failure(driver):
    driver.get("http://127.0.0.1:5500/webapp/login.html")

    driver.find_element(By.ID, "username").send_keys("user")
    driver.find_element(By.ID, "password").send_keys("wrong")
    driver.find_element(By.ID, "login-btn").click()

    time.sleep(1)
    alert = driver.switch_to.alert
    assert "credenciales" in alert.text.lower()
    alert.accept()
