"""Root Pytest configuration providing cross-browser WebDriver setup and teardown."""

import pytest

from utils.config import DEFAULT_BROWSER, HEADLESS
from utils.driver_factory import get_driver
from utils.logger import get_logger

logger = get_logger("conftest")


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=DEFAULT_BROWSER,
        choices=["chrome", "firefox", "edge", "safari"],
        help="Target browser: chrome, firefox, edge, or safari",
    )
    parser.addoption(
        "--headless",
        action="store",
        default=str(HEADLESS).lower(),
        choices=["true", "false"],
        help="Run browser in headless mode (true/false)",
    )


@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    headless = request.config.getoption("--headless").lower() == "true"

    logger.info("Starting %s driver (headless=%s) for %s", browser, headless, request.node.name)
    web_driver = get_driver(browser=browser, headless=headless)
    yield web_driver
    logger.info("Closing driver for %s", request.node.name)
    web_driver.quit()
