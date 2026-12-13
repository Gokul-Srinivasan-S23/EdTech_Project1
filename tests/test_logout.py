"""Logout test covering TC-10."""

import pytest
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.dashboard_page import DashboardPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.config import EXPLICIT_WAIT, LOGIN_URL, VALID_EMAIL, VALID_PASSWORD
from utils.logger import get_logger

logger = get_logger(__name__)


def test_logout(driver):
    """TC-10: Verify authenticated user can log out cleanly."""
    if not VALID_PASSWORD or VALID_PASSWORD == "YOUR_VALID_GUVI_PASSWORD":
        pytest.skip("Set GUVI_PASSWORD env var or update VALID_PASSWORD in utils/config.py")

    logger.info("Starting TC-10: Logout Test")
    login = LoginPage(driver)
    login.open_url(LOGIN_URL)
    login.login(VALID_EMAIL, VALID_PASSWORD)

    dashboard = DashboardPage(driver)
    dashboard.complete_profile_if_needed()
    dashboard.logout()

    home = HomePage(driver)
    login_btn = WebDriverWait(driver, EXPLICIT_WAIT).until(
        EC.visibility_of_element_located(home.LOGIN)
    )
    assert login_btn.is_displayed()
    logger.info("TC-10: Logout Test Passed")
