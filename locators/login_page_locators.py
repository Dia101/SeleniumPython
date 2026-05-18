from selenium.webdriver.common.by import By


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//*[@id='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "*[id='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "*[type='submit']")

    ERROR_NOTIFICATION = (By.XPATH, "//*[@data-type='error']//div//div")
