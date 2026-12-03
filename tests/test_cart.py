import allure
import pytest
from config.settings import SAUCE_USERNAME, SAUCE_PASSWORD
from pages.login_page import LoginPage


@pytest.mark.regression
@allure.title("Успешное добавление товара в карзину")
@allure.description("Добавление любого товара в карзину по названию")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("UI", "Regression")
def test_add_item_to_cart(driver):
    product_name = "Sauce Labs Onesie"
    price = "$7.99"
    login_page = LoginPage(driver)

    cart_page = (
        login_page
        .open()
        .login_success(SAUCE_USERNAME, SAUCE_PASSWORD)
        .open_product(product_name)
        .add_to_cart()
        .open_cart()
        .wait_until_opened()
    )

    products = cart_page.get_products()

    assert product_name in products
    assert cart_page.get_price(product_name) == price


@pytest.mark.regression
@allure.title("Успешное удаление товара из карзину")
@allure.description("Добавление товара в карзину и удаление из нее")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("UI", "Regression")
def test_remove_from_cart(driver):
    product_name = "Sauce Labs Onesie"
    login_page = LoginPage(driver)

    cart_page = (
        login_page
        .open()
        .login_success(SAUCE_USERNAME, SAUCE_PASSWORD)
        .open_product(product_name)
        .add_to_cart()
        .open_cart()
        .wait_until_opened()
        .remove_from_cart(product_name)
    )

    assert cart_page.is_product_removed(product_name)
