import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductPage(BasePage):
    ADD_TO_CART = (By.ID, 'add-to-cart')
    CART = (By.CSS_SELECTOR, '[data-test="shopping-cart-link"]')

    @allure.step("Добавление товара в карзину")
    def add_to_cart(self):
        self.click(self.ADD_TO_CART)
        return self

    @allure.step("Открытие страницы CartPage")
    def open_cart(self):
        self.click(self.CART)
        return CartPage(self.driver)
