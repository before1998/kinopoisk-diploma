from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from pages.base_page import BasePage
from typing import List


class SearchPage(BasePage):
    """Page Object для главной страницы Кинопоиска (поиск)"""

    # Универсальные локаторы
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='text'], input[name='kp_query'], input[placeholder*='Фильм']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit'], button[class*='search'], .search2__button")
    SEARCH_RESULTS = (By.CSS_SELECTOR, "[class*='searchResult'], [class*='SearchItem'], .searchResults-Item")
    FILM_LINK = (By.CSS_SELECTOR, "a[href*='/film/'], a[class*='searchResult']")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализация страницы поиска"""
        super().__init__(driver)

    def open_search_page(self) -> "SearchPage":
        """Открытие страницы поиска"""
        self.open("https://www.kinopoisk.ru/")
        return self

    def search_film(self, query: str) -> "SearchPage":
        """Поиск фильма по названию"""
        self.send_keys(self.SEARCH_INPUT, query)
        # Нажимаем Enter вместо кнопки (более надёжно)
        from selenium.webdriver.common.keys import Keys
        element = self.find_element(self.SEARCH_INPUT)
        element.send_keys(Keys.RETURN)
        return self

    def get_search_results(self) -> List[WebElement]:
        """Получение списка результатов поиска"""
        return self.find_elements(self.SEARCH_RESULTS)

    def click_first_film(self) -> None:
        """Клик по первому результату поиска (через JS для обхода перекрытий)"""
        self.click_with_js(self.FILM_LINK)
