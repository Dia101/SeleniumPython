from datetime import date

from dateutil.relativedelta import relativedelta

from locators.welcome_page_locators import WelcomePageLocators
from pages.base_page import BasePage


class WelcomePage(BasePage):
    locators = WelcomePageLocators

    MONTHS = {1: "янв.", 2: "февр.", 3: "мар.", 4: "апр.", 5: "май", 6: "июн.",
              7: "июл.", 8: "авг.", 9: "сент.", 10: "окт.", 11: "нояб.", 12: "дек."}

    PERIOD_DELTAS = {
        "Неделя": relativedelta(weeks=1),
        "Месяц": relativedelta(months=1),
        "3 месяца": relativedelta(months=3),
    }

    def page_is_open(self):
        return self.element_is_visible(self.locators.PAGE_TITLE).is_displayed()

    def check_title(self):
        return self.element_is_visible(self.locators.PAGE_TITLE).text

    def enter_token_in_search(self, token_name):
        search_input = self.element_is_visible(self.locators.TOKEN_SEARCH_INPUT)
        search_input.clear()
        search_input.send_keys(token_name)

    def get_all_token_names(self):
        tokens = self.elements_are_visible(self.locators.TABLE_TOKEN_NAMES)
        return [token.text for token in tokens]

    def enter_token_name_in_search(self, token_name):
        token = self.element_is_visible(self.locators.TOKEN_SEARCH_INPUT)
        token.clear()
        token.send_keys(token_name)

    def check_token_found_in_table(self, token_name):
        tokens = self.get_all_token_names()
        return token_name in tokens

    def get_token_change_value(self, token_name):
        by, pattern = self.locators.CHANGE_TOKEN_VALUE_PATTERN
        locator = (by, pattern.format(token_name))
        return self.element_is_visible(locator).text

    def get_token_change_color(self, token_name):
        by, pattern = self.locators.CHANGE_TOKEN_VALUE_PATTERN
        locator = (by, pattern.format(token_name))
        token_change = self.element_is_visible(locator)
        color = token_change.value_of_css_property("color")
        return color

    def get_period_variable(self):
        period_variable = self.element_is_visible(self.locators.PERIOD_VARIABLE).text
        return " ".join(period_variable.split())

    def select_period(self, period_name):
        by, pattern = self.locators.PERIOD_PATTERN
        locator = (by, pattern.format(period_name))
        self.element_is_visible(locator).click()

    def period_tab_is_selected(self, period_name):
        by, pattern = self.locators.PERIOD_PATTERN
        locator = (by, pattern.format(period_name))

        tab = self.element_is_visible(locator)

        return tab.get_attribute("aria-selected") == "true"

    def format_date(self, date_value):
        month = self.MONTHS[date_value.month]
        day = date_value.day
        year = str(date_value.year)[-2:]

        return f"{month} {day}, {year}"

    def get_range_expected_date(self, period):
        end_date = date.today()
        start_date = end_date - self.PERIOD_DELTAS[period]

        return f"{self.format_date(start_date)} - {self.format_date(end_date)}"

    # windows = self.driver.window_handles
    # driver.switch_to.window(windows[1])
