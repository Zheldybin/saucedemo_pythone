import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    @allure.step("Инициализация драйвера")
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step("Получение элемента по локатору")
    def find_element(self, locator):
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    @allure.step("Клик по выбронному элементу")
    def click(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step("Ввод текста в input")
    def input_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.send_keys(text)

    @allure.step("Получение текста из элемента страницы")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def wait_until(self, condition, timeout=10):
        return WebDriverWait(self.driver, timeout).until(condition)
