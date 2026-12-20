from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from pages.base_page import BasePage


class FilmCardPage(BasePage):
    """Page Object для страницы карточки фильма"""

    # Локаторы элементов
    FILM_TITLE = (By.CSS_SELECTOR, "h1 span")
    FILM_YEAR = (By.CSS_SELECTOR, ".film-info__year")
    FILM_RATING = (By.CSS_SELECTOR, ".ratingBall")
    FILM_DESCRIPTION = (By.CSS_SELECTOR, ".film-info__description")

    def __init__(self, driver: WebDriver) -> None:
        """Инициализация страницы карточки фильма"""
        super().__init__(driver)

    def get_film_title(self) -> str:
        """Получение названия фильма"""
        return self.get_text(self.FILM_TITLE)

    def get_film_year(self) -> str:
        """Получение года выпуска фильма"""
        return self.get_text(self.FILM_YEAR)

    def get_film_rating(self) -> str:
        """Получение рейтинга фильма"""
        return self.get_text(self.FILM_RATING)

    def get_film_description(self) -> str:
        """Получение описания фильма"""
        return self.get_text(self.FILM_DESCRIPTION)

    def is_film_card_loaded(self) -> bool:
        """Проверка, что страница фильма загрузилась"""
        return self.is_element_present(self.FILM_TITLE)
