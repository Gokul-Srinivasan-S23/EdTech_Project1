"""BasePage containing reusable Selenium wrapper methods without screenshot logic."""

from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import EXPLICIT_WAIT
from utils.logger import get_logger


class BasePage:
    """Base class for all Page Object classes."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, EXPLICIT_WAIT)
        self.logger = get_logger(self.__class__.__name__)

    def open_url(self, url: str) -> None:
        self.logger.info("Opening URL: %s", url)
        self.driver.get(url)

    def click(self, locator) -> None:
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)
        self.logger.info("Clicked element: %s", locator)

    def enter_text(self, locator, value: str) -> None:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(value)
        self.logger.info("Entered text into element: %s", locator)

    def is_visible(self, locator, timeout: int = EXPLICIT_WAIT) -> bool:
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return element.is_displayed()
        except TimeoutException:
            return False

    def is_clickable(self, locator, timeout: int = EXPLICIT_WAIT) -> bool:
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            return element.is_displayed() and element.is_enabled()
        except TimeoutException:
            return False

    def get_title(self) -> str:
        return self.driver.title

    def get_url(self) -> str:
        return self.driver.current_url
