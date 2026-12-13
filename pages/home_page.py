"""Page Object for the GUVI Homepage (single locator property per element)."""

from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    """Homepage locators and actions."""

    LOGIN = (By.XPATH, "//button[@id='login-btn']")
    SIGNUP = (By.XPATH, "//button[normalize-space()='Sign up']")
    COURSES = (By.XPATH, "//p[normalize-space()='Courses']")
    LIVE = (By.ID, "solutions")
    PRACTICE = (By.XPATH, "//p[normalize-space()='Practice']")
    CHATBOT = (By.ID, "zs_fl_chat")

    def open(self, url: str) -> None:
        self.open_url(url)

    def click_login(self) -> None:
        self.click(self.LOGIN)

    def click_signup(self) -> None:
        self.click(self.SIGNUP)

    def is_chatbot_visible(self, timeout: int = 30) -> bool:
        """Wait for the lazy-loaded Dobby / Chat Widget to become visible."""
        if self.is_visible(self.CHATBOT, timeout=3):
            return True
        try:
            self.driver.execute_script(
                "window.dispatchEvent(new Event('mousemove')); window.scrollTo(0, 250);"
            )
        except WebDriverException:
            pass
        return self.is_visible(self.CHATBOT, timeout=timeout)
