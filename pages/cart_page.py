import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAME = (By.CSS_SELECTOR, '.inventory_item_name')
    ITEM_PRICE = (By.CSS_SELECTOR, '.inventory_item_price')
    REMOVE_BTN = (By.CSS_SELECTOR, '.cart_button')
    CHECKOUT_BTN = (By.ID, 'checkout')
    CART_LIST = (By.CSS_SELECTOR, '[data-test="cart-list"]')

    def wait_until_opened(self):
        self.wait.until(EC.url_contains("/cart.html"))
        return self

    @allure.step("Получение списка товаров")
    def get_products(self):
        items = self.driver.find_elements(*self.CART_ITEMS)
        products = []
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            products.append(name)
        return products

    @allure.step("Получение цены товаров")
    def get_price(self, product_name):
        items = self.driver.find_elements(*self.CART_ITEMS)
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                return item.find_element(*self.ITEM_PRICE).text
        raise ValueError("Товара нет в корзине")

    @allure.step("Удаление товара из карзины")
    def remove_from_cart(self, product_name):
        items = self.driver.find_elements(*self.CART_LIST)
        for item in items:
            name = item.find_element(*self.ITEM_NAME).text
            if name == product_name:
                item.find_element(*self.REMOVE_BTN).click()
        return self

    @allure.step("Проверка удалился ли товар")
    def is_product_removed(self, product_name):
        for item in self.driver.find_elements(*self.CART_ITEMS):
            if item.find_element(*self.ITEM_NAME).text == product_name:
                return False
        return True

    @allure.step("переход на страницу checkout")
    def open_checkout(self):
        self.click(self.CHECKOUT_BTN)
        return CheckoutPage(self.driver)
