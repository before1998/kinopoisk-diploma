import allure
import pytest
from selenium.webdriver import Chrome
from selenium.webdriver.chrome.options import Options
from typing import Generator
from pages.search_page import SearchPage
from pages.film_card_page import FilmCardPage


@pytest.fixture(scope="function")
def driver() -> Generator[Chrome, None, None]:
    """Фикстура для создания и закрытия браузера"""
    options = Options()
    options.add_argument("--start-maximized")
    browser = Chrome(options=options)
    yield browser
    browser.quit()


@allure.feature("UI тестирование Кинопоиска")
class TestKinopoiskUI:
    """Класс с UI-тестами для сайта Кинопоиск"""

    @allure.story("Поиск фильмов")
    @allure.title("Позитивный тест: поиск фильма по названию")
    @pytest.mark.ui
    def test_search_film_by_name(self, driver: Chrome) -> None:
        """Проверка поиска фильма по названию"""
        with allure.step("Открытие главной страницы Кинопоиска"):
            search_page = SearchPage(driver)
            search_page.open_search_page()

        with allure.step("Ввод названия фильма 'Матрица' в поисковую строку"):
            search_page.search_film("Матрица")

        with allure.step("Проверка, что результаты поиска отображаются"):
            results = search_page.get_search_results()
            assert len(results) > 0, "Список результатов поиска пуст"

    @allure.story("Карточка фильма")
    @allure.title("Позитивный тест: переход к карточке фильма")
    @pytest.mark.ui
    def test_open_film_card(self, driver: Chrome) -> None:
        """Проверка перехода к карточке фильма"""
        with allure.step("Поиск фильма 'Интерстеллар'"):
            search_page = SearchPage(driver)
            search_page.open_search_page()
            search_page.search_film("Интерстеллар")

        with allure.step("Клик по первому результату поиска"):
            search_page.click_first_film()

        with allure.step("Проверка, что страница фильма загрузилась"):
            film_card = FilmCardPage(driver)
            assert film_card.is_film_card_loaded(), "Страница фильма не загрузилась"

    @allure.story("Карточка фильма")
    @allure.title("Позитивный тест: проверка названия фильма")
    @pytest.mark.ui
    def test_film_title_displayed(self, driver: Chrome) -> None:
        """Проверка отображения названия фильма"""
        with allure.step("Поиск фильма 'Начало'"):
            search_page = SearchPage(driver)
            search_page.open_search_page()
            search_page.search_film("Начало")
            search_page.click_first_film()

        with allure.step("Проверка, что название фильма содержит 'Начало'"):
            film_card = FilmCardPage(driver)
            title = film_card.get_film_title()
            assert "Начало" in title, f"Ожидалось 'Начало' в названии, получено: {title}"

    @allure.story("Главная страница")
    @allure.title("Позитивный тест: открытие главной страницы")
    @pytest.mark.ui
    def test_main_page_opens(self, driver: Chrome) -> None:
        """Проверка открытия главной страницы"""
        with allure.step("Открытие главной страницы Кинопоиска"):
            search_page = SearchPage(driver)
            search_page.open_search_page()

        with allure.step("Проверка, что поисковая строка отображается"):
            assert search_page.is_element_present(SearchPage.SEARCH_INPUT), \
                "Поисковая строка не найдена на главной странице"

    @allure.story("Поиск фильмов")
    @allure.title("Позитивный тест: поиск по частичному совпадению")
    @pytest.mark.ui
    def test_search_partial_match(self, driver: Chrome) -> None:
        """Проверка поиска по частичному совпадению названия"""
        with allure.step("Ввод части названия 'Матри' в поисковую строку"):
            search_page = SearchPage(driver)
            search_page.open_search_page()
            search_page.search_film("Матри")

        with allure.step("Проверка, что результаты поиска содержат релевантные фильмы"):
            results = search_page.get_search_results()
            assert len(results) > 0, "Список результатов поиска пуст при частичном совпадении"


if __name__ == "__main__":
    pytest.main(["-v", "--alluredir=allure-results", __file__])
