import allure
import pytest

from pages.login_page import LoginPage

@pytest.mark.smoke
@allure.title("Логин в систему")
@allure.description("Проверка разных вариантов не успешного логина в систему")
@allure.severity(allure.severity_level.NORMAL)
@allure.tag("UI", "Smoke")
@pytest.mark.parametrize(
    'login, password, error_text',
    [
        ('locked_out_user', 'secret_sauce', 'Epic sadface: Sorry, this user has been locked out.'),
        ('c', "", 'Epic sadface: Password is required'),
        ('v', 'g', 'Epic sadface: Username and password do not match any user in this service'),
        ("", 'g', 'Epic sadface: Username is required'),
    ]
)
def test_failed_login(driver, login, password, error_text):
    result_login = LoginPage(driver)
    result_login.open().login(login, password)

    assert error_text == result_login.get_text(LoginPage.ERROR_MESSAGE)
