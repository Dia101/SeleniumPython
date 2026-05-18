import time
import random

import pytest

from data.user_factory import UserFactory
from pages.welcome_page import WelcomePage


class TestMainPage:
    def test_table_tokens_search_and_change_value_color(self, driver, login_as):
        user = UserFactory.admin()
        welcome_page = WelcomePage(driver)
        login_as(user)
        time.sleep(1)

        assert welcome_page.page_is_open() is True

        assert welcome_page.check_title() == "Статистика"

        names = welcome_page.get_all_token_names()
        assert len(names) > 0
        time.sleep(1)

        random_token = random.choice(names)
        welcome_page.enter_token_in_search(random_token)

        assert welcome_page.check_token_found_in_table(random_token) is True, "Поиск токена по имени не сработал"

        time.sleep(1)

        change_value = welcome_page.get_token_change_value(random_token)
        change_color = welcome_page.get_token_change_color(random_token)

        if change_value.startswith("-"):
            assert change_color == "rgba(243, 34, 34, 1)", "Ошибочный цвет изменения токена (24ч), ожидался красный"
        else:
            assert change_color == "rgba(46, 205, 153, 1)", "Ошибочный цвет изменения токена (24ч), ожидался зеленый"

        time.sleep(10)

    @pytest.mark.parametrize("period", ["Неделя", "Месяц", "3 месяца"])
    def test_check_date(self, driver, login_as, period):
        user = UserFactory.admin()
        welcome_page = WelcomePage(driver)
        login_as(user)
        time.sleep(1)

        assert welcome_page.page_is_open() is True
        assert welcome_page.check_title() == "Статистика"

        welcome_page.select_period(period)
        time.sleep(1)

        assert welcome_page.period_tab_is_selected(period) is True, "Ошибка выбора периода"

        expected_range_date = welcome_page.get_range_expected_date(period)
        period_value = welcome_page.get_period_variable()

        assert expected_range_date in period_value, "Период не совпал с ожидаемым"
