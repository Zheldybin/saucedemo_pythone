import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class FinishOrder(BasePage):
    COMPLETE_HEADER = (By.CSS_SELECTOR, '[data-test="complete-header"]')

    @allure.step("Получение текста об успешном оформлении")
    def text_complete_header(self):
        return self.get_text(self.COMPLETE_HEADER)