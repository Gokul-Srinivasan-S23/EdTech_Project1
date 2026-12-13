"""Authentication login tests covering TC-6 (valid login) and TC-7 (invalid login)."""

import pytest
from selenium.webdriver.support.ui import WebDriverWait

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from utils.config import (
    EXPLICIT_WAIT,
    INVALID_EMAIL,
    INVALID_PASSWORD,
    LOGIN_URL,
    VALID_EMAIL,
    VALID_PASSWORD,
)
from utils.logger import get_logger

logger = get_logger(__name__)


def test_valid_login(driver):
    """TC-6: Verify login functionality with valid credentials."""
    if not VALID_PASSWORD or VALID_PASSWORD == "YOUR_VALID_GUVI_PASSWORD":
        pytest.skip("Set GUVI_PASSWORD env var or update VALID_PASSWORD in utils/config.py")

    logger.info("Starting TC-6: Valid Login Test")
    login = LoginPage(driver)
    login.open_url(LOGIN_URL)
    login.login(VALID_EMAIL, VALID_PASSWORD)

    WebDriverWait(driver, EXPLICIT_WAIT).until(lambda d: "sign-in" not in d.current_url)
    dashboard = DashboardPage(driver)
    dashboard.complete_profile_if_needed()

    assert "sign-in" not in login.get_url()
    logger.info("TC-6: Valid Login Test Passed")


def test_invalid_login(driver):
    """TC-7: Verify login fails with invalid credentials and displays an error message."""
    logger.info("Starting TC-7: Invalid Login Test")
    login = LoginPage(driver)
    login.open_url(LOGIN_URL)
    login.login(INVALID_EMAIL, INVALID_PASSWORD)

    error_text = login.get_error_message()
    assert error_text in (
        "Incorrect Email or Password",
        "Oh! No profile exists with this Email ID. Click here to Sign Up",
    )
    logger.info("TC-7: Invalid Login Test Passed (%s)", error_text)
