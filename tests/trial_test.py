import time

from pages.base_page import BasePage


def test(driver):
    page = BasePage(driver)
    page.open("https://skyrexio.com/")
    time.sleep(10)
