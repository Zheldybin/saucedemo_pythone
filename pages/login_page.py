import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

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

    @allure.step("Ввод логина и пароля")
    def login(self, username, password):
        self.input_text(self.USERNAME, username)
        self.input_text(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        WebDriverWait(self.driver, 10).until(
            lambda d: "inventory.html" in d.current_url
                      or d.find_elements(*self.ERROR_MESSAGE)
        )
        if "inventory.html" in self.driver.current_url:
            return ProductsPage(self.driver)
        return self
