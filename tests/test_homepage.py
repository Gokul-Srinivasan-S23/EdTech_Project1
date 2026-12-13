"""Homepage and navigation tests covering TC-1, TC-2, TC-3, TC-4, TC-5, TC-8, and TC-9."""

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.home_page import HomePage
from utils.config import EXPECTED_TITLE, EXPLICIT_WAIT, URL
from utils.logger import get_logger

logger = get_logger(__name__)


def test_url(driver):
    """TC-1: Verify whether https://www.guvi.in is valid and loads without error."""
    logger.info("Starting TC-1: URL Test")
    home = HomePage(driver)
    home.open(URL)

    assert "guvi.in" in home.get_url()
    assert driver.execute_script("return document.readyState") == "complete"
    logger.info("TC-1: URL Test Passed")


def test_title(driver):
    """TC-2: Verify whether the title of the webpage matches the expected value."""
    logger.info("Starting TC-2: Title Test")
    home = HomePage(driver)
    home.open(URL)

    assert home.get_title() == EXPECTED_TITLE
    logger.info("TC-2: Title Test Passed")


def test_login_button(driver):
    """TC-3: Verify visibility and clickability of the Login button."""
    logger.info("Starting TC-3: Login Button Test")
    home = HomePage(driver)
    home.open(URL)

    assert home.is_visible(home.LOGIN)
    assert home.is_clickable(home.LOGIN)
    home.click_login()

    WebDriverWait(driver, EXPLICIT_WAIT).until(EC.url_contains("/sign-in"))
    assert "sign-in" in home.get_url()
    logger.info("TC-3: Login Button Test Passed")


def test_signup_button(driver):
    """TC-4: Verify visibility and clickability of the Sign-Up button."""
    logger.info("Starting TC-4: Sign-Up Button Test")
    home = HomePage(driver)
    home.open(URL)

    assert home.is_visible(home.SIGNUP)
    assert home.is_clickable(home.SIGNUP)
    home.click_signup()

    WebDriverWait(driver, EXPLICIT_WAIT).until(EC.url_contains("/register"))
    assert "register" in home.get_url()
    logger.info("TC-4: Sign-Up Button Test Passed")


def test_signup_page(driver):
    """TC-5: Click Sign-Up button and validate redirected https://www.guvi.in/register/ URL."""
    logger.info("Starting TC-5: Sign-Up Page Test")
    home = HomePage(driver)
    home.open(URL)
    home.click_signup()

    WebDriverWait(driver, EXPLICIT_WAIT).until(EC.url_contains("/register"))
    assert home.get_url().startswith("https://www.guvi.in/register")
    logger.info("TC-5: Sign-Up Page Test Passed")


def test_menu(driver):
    """TC-8: Verify homepage menu items (Courses, LIVE Classes, Practice) are displayed."""
    logger.info("Starting TC-8: Menu Test")
    home = HomePage(driver)
    home.open(URL)

    assert home.is_visible(home.COURSES)
    assert home.is_visible(home.LIVE)
    assert home.is_visible(home.PRACTICE)
    logger.info("TC-8: Menu Test Passed")


def test_chat_bot(driver):
    """TC-9: Validate that the Dobby Guvi Assistant is present on the page."""
    logger.info("Starting TC-9: Dobby Chatbot Test")
    home = HomePage(driver)
    home.open(URL)

    assert home.is_chatbot_visible()
    logger.info("TC-9: Dobby Chatbot Test Passed")
