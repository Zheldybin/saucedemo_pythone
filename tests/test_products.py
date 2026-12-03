import allure
import pytest
from config.settings import SAUCE_USERNAME, SAUCE_PASSWORD
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

@pytest.mark.regression
@allure.title("Сортировка товаров")
@allure.description("Проверка разных вариантов сортировки товаров")
@allure.severity(allure.severity_level.MINOR)
@allure.tag("UI", "Regression")
@pytest.mark.parametrize(
    "sort_value, get_data, reverse",
    [
        (ProductsPage.SORT_LOW_TO_HIGH, ProductsPage.get_prices, False),
        (ProductsPage.SORT_HIGH_TO_LOW, ProductsPage.get_prices, True),
        (ProductsPage.SORT_A_TO_Z, ProductsPage.get_names, False),
        (ProductsPage.SORT_Z_TO_A, ProductsPage.get_names, True),
    ]
)
def test_sorting(driver, sort_value, get_data, reverse):
    login_page = LoginPage(driver)

    products_sort_page = (
        login_page
        .open()
        .login_success(SAUCE_USERNAME, SAUCE_PASSWORD)
        .sort(sort_value)
    )
    actual = get_data(products_sort_page)
    expected = sorted(actual, reverse=reverse)
    assert actual == expected
