import os
import pytest

# Carpeta donde guardaremos screenshots
SCREEN_DIR = "reports/screenshots"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Captura el resultado del test (PASSED/FAILED) y guarda el report."""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page):
    """
    Fixture automático.
    Si el test falla, toma screenshot con Playwright y lo guarda en reports/screenshots.
    """
    yield

    if request.node.rep_call.failed:
        os.makedirs(SCREEN_DIR, exist_ok=True)
        filename = request.node.name.replace(" ", "_") + ".png"
        path = os.path.join(SCREEN_DIR, filename)
        page.screenshot(path=path, full_page=True)
