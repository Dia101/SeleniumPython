import time
import unittest

import pytest

from data.user_factory import UserFactory
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.welcome_page import WelcomePage


class TestLoginPage:

    def test_correct_login(self, driver, login):
        user = UserFactory().admin()
        welcome_page = WelcomePage(driver)
        login(user)
        time.sleep(1)

        assert welcome_page.page_is_open() is True
        assert welcome_page.check_title() == "Статистика"

    def test_incorrect_login(self, driver, login_as):
        user = UserFactory().invalid_user()
        login_page: LoginPage = login_as(user)
        time.sleep(1)

        assert login_page.is_error_message_apper(), "Сообщение об ошибке не появилось"
        assert login_page.get_error_message() == "Неверный email или пароль" or "Произошла ошибка. Пожалуйста, попробуйте снова или обратитесь в поддержку."
