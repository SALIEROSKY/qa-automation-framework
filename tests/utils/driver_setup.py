from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture(scope="session")
def driver():
    browser = os.getenv("BROWSER", "chrome").lower()

    if browser == "chrome":
        options = Options()
        options.add_argument("--start-maximized")
        driver = webdriver.Chrome(options=options)
    elif browser == "edge":
        driver = webdriver.Edge()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Navegador no soportado: {browser}")

    yield driver
    driver.quit()
