from selenium.webdriver.common.by import By


class WelcomePageLocators:
    PAGE_TITLE = (By.XPATH, "//h2")
    TABLE_TOKEN_NAMES = (By.XPATH, "//table//tbody//tr//td[1]//span")
    TOKEN_SEARCH_INPUT = (By.CSS_SELECTOR, "*[id='tableSearch']")
    CHANGE_TOKEN_VALUE_PATTERN = (By.XPATH, "//table//tbody//tr[.//td[1]//span[text()='{}']]//td[3]//span")
    PERIOD_PATTERN = (By.XPATH, "//button[@role='tab' and text()='{}']")
    PERIOD_VARIABLE = (By.XPATH, "(//button[.//span[text() = 'Дата']])[1]")
