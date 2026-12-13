"""Page Object for the post-login GUVI Dashboard (single locator property per element)."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Dashboard profile, onboarding popup, and logout locators and actions."""

    PROFILE_DROPDOWN = (By.XPATH, "//div[contains(@class,'account-box-toggler')]")
    LOGOUT = (By.ID, "signout")

    # Post-login onboarding popup locators
    ONBOARDING_FORM = (By.ID, "onboarding-popup-form")
    LANGUAGE_DROPDOWN = (By.XPATH, "//div[contains(@class,'ss-main')]")
    ENGLISH = (By.XPATH, "//div[@class='ss-option' and normalize-space()='English']")
    NEXT = (By.XPATH, "//button[@type='button' and normalize-space()='Next']")
    PYTHON_DEVELOPER = (By.XPATH, "//button[contains(.,'Python Developer')]")
    START_LEARNING = (By.XPATH, "//button[normalize-space()='Start Learning']")

    def complete_profile_if_needed(self) -> None:
        """Fill and dismiss the onboarding popup if it appears after login."""
        wait = WebDriverWait(self.driver, 8)
        try:
            wait.until(EC.element_to_be_clickable(self.LANGUAGE_DROPDOWN)).click()
            wait.until(EC.element_to_be_clickable(self.ENGLISH)).click()
            wait.until(EC.element_to_be_clickable(self.NEXT)).click()

            wait.until(EC.element_to_be_clickable(self.PYTHON_DEVELOPER)).click()
            wait.until(EC.element_to_be_clickable(self.NEXT)).click()

            wait.until(EC.element_to_be_clickable(self.START_LEARNING)).click()
            wait.until(EC.invisibility_of_element_located(self.ONBOARDING_FORM))
        except TimeoutException:
            pass

    def logout(self) -> None:
        """Open profile dropdown and click Sign Out."""
        self.click(self.PROFILE_DROPDOWN)
        self.click(self.LOGOUT)
