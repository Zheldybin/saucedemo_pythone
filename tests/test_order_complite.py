import allure
import pytest
from config.settings import SAUCE_USERNAME, SAUCE_PASSWORD
from pages.login_page import LoginPage

@pytest.mark.regression
@pytest.mark.smoke
@allure.title("Успешное оформление товара")
@allure.description("Оформление товара с разными получателями")
@allure.severity(allure.severity_level.CRITICAL)
@allure.tag("UI", "Regression", "Smoke")
@pytest.mark.parametrize(
    "last_name, first_name, zip_code",
    [
        ("test_last_name_1", "test_first_name_1", "test_zip_code_1"),
        ("test_last_name_2", "test_first_name_2", "test_zip_code_2"),
        ("test_last_name_3", "test_first_name_3", "test_zip_code_3"),
        ("test_last_name_3", "test_first_name_3", "test_zip_code_3"),
    ]
)
def test_order(driver, last_name, first_name, zip_code, finish_page=None):
    product_name = "Sauce Labs Onesie"
    complete_text = "Thank you for your order!"
    login_page = LoginPage(driver)

    cart_page = (
        login_page
        .open()
        .login_success(SAUCE_USERNAME, SAUCE_PASSWORD)
        .open_product(product_name)
        .add_to_cart()
        .open_cart()
        .open_checkout()
        .checkout(last_name, first_name, zip_code)
        .open_finish()
    )

    assert cart_page.text_complete_header() == complete_text
