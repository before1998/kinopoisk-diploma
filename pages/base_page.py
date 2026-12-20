from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from typing import Optional


class BasePage:
    """Базовый класс для всех страниц с общими методами"""

    def __init__(self, driver: WebDriver) -> None:
        """Инициализация базовой страницы"""
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout=10)

    def open(self, url: str) -> "BasePage":
        """Открытие страницы по URL"""
        self.driver.get(url)
        return self

    def find_element(self, locator: tuple) -> WebElement:
        """Поиск элемента с явным ожиданием"""
        return self.wait.until(EC.presence_of_element_located(locator))

    def find_elements(self, locator: tuple) -> list:
        """Поиск списка элементов с явным ожиданием"""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator: tuple) -> None:
        """Клик по элементу"""
        element = self.find_element(locator)
        element.click()

    def click_with_js(self, locator: tuple) -> None:
        """Клик по элементу через JavaScript (обходит перекрытия)"""
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def send_keys(self, locator: tuple, text: str) -> None:
        """Ввод текста в поле"""
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        """Получение текста элемента"""
        element = self.find_element(locator)
        return element.text

    def is_element_present(self, locator: tuple, timeout: int = 5) -> bool:
        """Проверка наличия элемента на странице"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except Exception:
            return False
