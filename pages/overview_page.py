import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.finish_order import FinishOrder


class OverviewPage(BasePage):
    FINISH = (By.ID, 'finish')

    @allure.step("Открытие страницы FinishOrder")
    def open_finish(self):
        self.click(self.FINISH)
        return FinishOrder(self.driver)
