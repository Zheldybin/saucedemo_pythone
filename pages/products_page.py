import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.product_page import ProductPage


class ProductsPage(BasePage):
    PRODUCTS = (By.CSS_SELECTOR, ".inventory_item")
    PRODUCT_NAME = (By.CSS_SELECTOR, ".inventory_item_name")
    SORT_SELECT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".inventory_item_price")
    SORT_A_TO_Z = "az"
    SORT_Z_TO_A = "za"
    SORT_LOW_TO_HIGH = "lohi"
    SORT_HIGH_TO_LOW = "hilo"

    @allure.step("Открытие страницы товара")
    def open_product(self, product_name):
        products = self.driver.find_elements(*self.PRODUCTS)
        for product in products:
            name = product.find_element(*self.PRODUCT_NAME)
            if name.text.strip() == product_name.strip():
                name.click()
                self.wait_until(EC.url_contains("inventory-item.html"))
                return ProductPage(self.driver)
        raise AssertionError(f"Товар '{product_name}' не найден на странице")

    @allure.step("Сортировка товаров в каталоге")
    def sort(self, sort_value):
        select = Select(self.find_element(self.SORT_SELECT))
        select.select_by_value(sort_value)
        return self

    @allure.step("Получение цены товара")
    def get_prices(self):
        elements = self.driver.find_elements(*self.PRODUCT_PRICE)
        prices = []
        for el in elements:
            price_text = el.text
            price_text = price_text.replace("$", "")
            price = float(price_text)
            prices.append(price)
        return prices

    @allure.step("Получение названия товара")
    def get_names(self):
        elements = self.driver.find_elements(*self.PRODUCT_NAME)
        names = []
        for el in elements:
            names.append(el.text)
        return names
