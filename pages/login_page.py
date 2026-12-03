import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.products_page import ProductsPage


class LoginPage(BasePage):
    USERNAME = (By.ID, 'user-name')
    PASSWORD = (By.ID, 'password')
    LOGIN_BTN = (By.ID, 'login-button')
    ERROR_MESSAGE = (By.CSS_SELECTOR, '[data-test="error"]')

    @allure.step("Открытие страницы saucedemo")
    def open(self):
        self.driver.get('https://www.saucedemo.com/')
        return self

    def fill_and_submit(self, username, password):
        self.input_text(self.USERNAME, username)
        self.input_text(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    @allure.step("Успешная авторизация")
    def login_success(self, username, password):
        self.fill_and_submit(username, password)
        self.wait_until(EC.url_contains("inventory.html"))
        return ProductsPage(self.driver)

    def login_failure(self, username, password):
        self.fill_and_submit(username, password)
        return self

    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)