import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.overview_page import OverviewPage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, 'first-name')
    LAST_NAME = (By.ID, 'last-name')
    ZIP_CODE = (By.ID, 'postal-code')
    CONTINUE_BTN = (By.ID, 'continue')

    @allure.step("Заполнение формы получателя товара")
    def checkout(self, last_name, first_name, zip_code):
        self.input_text(self.FIRST_NAME, first_name)
        self.input_text(self.LAST_NAME, last_name)
        self.input_text(self.ZIP_CODE, zip_code)
        self.click(self.CONTINUE_BTN)
        return OverviewPage(self.driver)
