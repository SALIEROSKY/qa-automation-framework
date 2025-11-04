# tests/conftest.py
import os
import pytest
from datetime import datetime
from utils.driver_setup import driver

# Carpeta para guardar capturas
SCREENSHOT_DIR = os.path.join(os.path.dirname(__file__), "../reports/screenshots")

def pytest_configure(config):
    """Crea la carpeta de screenshots si no existe."""
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura pantallas automáticas en caso de fallo."""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver_fixture = item.funcargs.get("driver", None)
        if driver_fixture is not None:
            timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(SCREENSHOT_DIR, screenshot_name)
            driver_fixture.save_screenshot(screenshot_path)
            if os.path.exists(screenshot_path):
                # Adjunta la captura al reporte HTML
                extra = getattr(rep, "extra", [])
                html = f'<div><img src="../reports/screenshots/{screenshot_name}" ' \
                f'alt="screenshot" style="width:480px;height:270px;" ' \
                    f'onclick="window.open(this.src)" /></div>'
                extra.append(pytest.html.extras.html(html))
                rep.extra = extra
