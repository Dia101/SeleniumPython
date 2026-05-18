import time

from selenium.common import TimeoutException
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage
from selenium.webdriver import Keys


class LoginPage(BasePage):
    locators = LoginPageLocators()

    def fill_in_login_from(self, user):
        email = self.element_is_visible(self.locators.EMAIL_INPUT)
        email.clear()
        email.send_keys(user.email)

        time.sleep(1)
        password = self.element_is_visible(self.locators.PASSWORD_INPUT)
        password.clear()
        password.send_keys(user.password)
        self.element_is_clickable(self.locators.SUBMIT_BUTTON).click()

    def is_error_message_apper(self) -> bool:
        try:
            return bool(self.element_is_visible(self.locators.ERROR_NOTIFICATION, timeout=3))
        except TimeoutException:
            return False

    def get_error_message(self) -> str:
        text = self.element_is_visible(self.locators.ERROR_NOTIFICATION).text
        return text
