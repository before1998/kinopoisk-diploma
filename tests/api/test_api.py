import allure
import pytest
import requests
from typing import Any


@allure.feature("API тестирование Kinopoisk")
class TestKinopoiskAPI:
    """Класс с API-тестами для Kinopoisk API Unofficial"""

    @allure.story("Поиск фильмов")
    @allure.title("Позитивный тест: поиск фильма по ключевому слову")
    @pytest.mark.api
    def test_search_film_by_keyword(self, api_client: requests.Session) -> None:
        """Проверка успешного поиска фильма по ключевому слову"""
        with allure.step("Отправка GET-запроса на поиск фильма 'Интерстеллар'"):
            response = api_client.get(
                f"{api_client.base_url}/api/v2.1/films/search-by-keyword",
                params={"keyword": "Интерстеллар"}
            )

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        with allure.step("Проверка структуры ответа"):
            data = response.json()
            assert "films" in data, "В ответе отсутствует поле 'films'"
            assert len(data["films"]) > 0, "Список фильмов пуст"

        with allure.step("Проверка, что первый фильм - Интерстеллар"):
            first_film = data["films"][0]
            assert "Интерстеллар" in first_film.get("nameRu", ""), \
                f"Ожидался фильм 'Интерстеллар', получен {first_film.get('nameRu')}"

    @allure.story("Детали фильма")
    @allure.title("Позитивный тест: получение деталей фильма по ID")
    @pytest.mark.api
    def test_get_film_details(self, api_client: requests.Session) -> None:
        """Проверка получения детальной информации о фильме"""
        with allure.step("Получение ID фильма через поиск"):
            search_response = api_client.get(
                f"{api_client.base_url}/api/v2.1/films/search-by-keyword",
                params={"keyword": "Матрица"}
            )
            film_id = search_response.json()["films"][0]["filmId"]

        with allure.step(f"Отправка GET-запроса для получения деталей фильма с ID {film_id}"):
            response = api_client.get(f"{api_client.base_url}/api/v2.2/films/{film_id}")

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        with allure.step("Проверка наличия обязательных полей"):
            data = response.json()
            assert "kinopoiskId" in data, "Отсутствует поле 'kinopoiskId'"
            assert "nameRu" in data, "Отсутствует поле 'nameRu'"
            assert data["kinopoiskId"] == film_id, "ID фильма не совпадает"

    @allure.story("Фильтрация фильмов")
    @allure.title("Позитивный тест: фильтрация фильмов по рейтингу")
    @pytest.mark.api
    def test_filter_films_by_rating(self, api_client: requests.Session) -> None:
        """Проверка фильтрации фильмов по рейтингу от 8 до 10"""
        with allure.step("Отправка GET-запроса с фильтрами ratingFrom=8, ratingTo=10"):
            response = api_client.get(
                f"{api_client.base_url}/api/v2.2/films",
                params={"ratingFrom": 8, "ratingTo": 10, "type": "FILM", "page": 1}
            )

        with allure.step("Проверка статус-кода 200"):
            assert response.status_code == 200, f"Ожидался 200, получен {response.status_code}"

        with allure.step("Проверка структуры ответа"):
            data = response.json()
            assert "items" in data, "В ответе отсутствует поле 'items'"
            assert len(data["items"]) > 0, "Список фильмов пуст"

        with allure.step("Проверка рейтинга каждого фильма"):
            for film in data["items"][:5]:  # Проверяем первые 5
                if film.get("ratingKinopoisk") is not None:
                    assert film["ratingKinopoisk"] >= 8, \
                        f"Рейтинг фильма {film.get('nameRu')} меньше 8: {film['ratingKinopoisk']}"

    @allure.story("Негативные тесты")
    @allure.title("Негативный тест: запрос с невалидным API-ключом")
    @pytest.mark.api
    def test_invalid_api_key(self, base_url: str) -> None:
        """Проверка отказа в доступе при невалидном API-ключе"""
        with allure.step("Отправка GET-запроса с невалидным ключом"):
            response = requests.get(
                f"{base_url}/api/v2.1/films/search-by-keyword",
                params={"keyword": "Тест"},
                headers={"X-API-KEY": "invalid_key_123"}
            )

        with allure.step("Проверка статус-кода 401 или 403"):
            assert response.status_code in [401, 403], \
                f"Ожидался 401 или 403, получен {response.status_code}"

    @allure.story("Негативные тесты")
    @allure.title("Негативный тест: поиск с пустым параметром keyword (выявление бага)")
    @pytest.mark.api
    @pytest.mark.xfail(reason="BUG-001: API возвращает 200 вместо 400 при пустом keyword")
    def test_empty_keyword(self, api_client: requests.Session) -> None:
        """
        Проверка обработки пустого параметра keyword.
        Ожидаемый результат: 400 Bad Request.
        Фактический: 200 OK (подтверждённый баг BUG-001).
        Маркер xfail показывает, что тест ожидаемо падает из-за известного бага.
        """
        with allure.step("Отправка GET-запроса с пустым keyword"):
            response = api_client.get(
                f"{api_client.base_url}/api/v2.1/films/search-by-keyword",
                params={"keyword": ""}
            )

        with allure.step("Проверка статус-кода 400 (ожидаемый, но баг возвращает 200)"):
            assert response.status_code == 400, \
                f"BUG-001 подтверждён: ожидался 400, получен {response.status_code}"


if __name__ == "__main__":
    pytest.main(["-v", "--alluredir=allure-results", __file__])
    