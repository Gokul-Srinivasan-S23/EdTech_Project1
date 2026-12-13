"""Page Object for the GUVI Login page (single locator property per element)."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from utils.config import IMPLICIT_WAIT


class LoginPage(BasePage):
    """Login page locators and actions."""

    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    LOGIN = (By.ID, "login-btn")
    ERROR = (By.CLASS_NAME, "invalid-feedback")

    def login(self, email: str, password: str) -> None:
        self.enter_text(self.EMAIL, email)
        self.enter_text(self.PASSWORD, password)
        self.click(self.LOGIN)

    def get_error_message(self, timeout: int = 10) -> str:
        """Wait for a visible non-empty invalid-feedback error message."""
        def _visible_error(driver) -> str:
            for element in driver.find_elements(*self.ERROR):
                if element.is_displayed() and element.text.strip():
                    return element.text.strip()
            return ""

        self.driver.implicitly_wait(0)
        try:
            return WebDriverWait(self.driver, timeout).until(_visible_error)
        except TimeoutException:
            return ""
        finally:
            self.driver.implicitly_wait(IMPLICIT_WAIT)
