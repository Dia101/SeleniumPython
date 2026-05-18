import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage


@pytest.fixture(scope="function")
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def login_as(driver):
    def _login_as_(user):
        page = LoginPage(driver)
        page.open("https://app.skyrexio.com")
        page.fill_in_login_from(user)
        return page

    return _login_as_
