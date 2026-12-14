import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import Page
from pages.login_page import LoginPage

load_dotenv()

@pytest.fixture()
def login_page(page: Page):
    lp = LoginPage(page)
    lp.navigate(os.getenv("BASE_URL"))
    return lp
    # print("Login Successfully")

# To attach the report screenshots
from pathlib import Path
import pytest
from slugify import slugify
import allure


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    # We only care about the actual test execution phase ("call")
    if report.when == "call":
        xfail = hasattr(report, "wasxfail")

        # Check if the test actually failed or is an expected failure (xfail)
        is_failure = report.failed or (xfail and report.skipped)

        if is_failure and "page" in item.funcargs:
            page = item.funcargs["page"]

            # Create directory and paths safely
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            screen_file = screenshot_dir / f"{slugify(item.nodeid)}.png"

            # Take the screenshot
            page.screenshot(path=str(screen_file))

            # 1. Attach to HTML Report if plugin is active
            if pytest_html:
                extra.append(pytest_html.extras.png(str(screen_file)))
            # 2. Attach to Allure Report
            allure.attach.file(
                source=str(screen_file),
                name=f"Failure Screenshot - {item.name}",
                attachment_type=allure.attachment_type.PNG
            )
        report.extra = extra

