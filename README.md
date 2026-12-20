# Дипломный проект: Тестирование Kinopoisk API Unofficial

## Описание проекта
Автоматизированное тестирование сервиса Kinopoisk API Unofficial (kinopoiskapiunofficial.tech).
Проект включает API и UI тесты с использованием Python, pytest, Selenium и Allure.

## Стек технологий
- Python 3.15
- pytest 7.4.3
- requests 2.31.0
- selenium 4.15.2
- allure-pytest 2.13.2

## Структура проекта
kinopoisk-diploma/
├── config.json # Конфигурация (URL, API ключ)
├── conftest.py # Фикстуры pytest
├── pytest.ini # Конфигурация pytest
├── requirements.txt # Зависимости
├── pages/ # Page Object модели
│ ├── base_page.py
│ ├── search_page.py
│ └── film_card_page.py
├── tests/
│ ├── api/
│ │ └── test_api.py # API тесты
│ └── ui/
│ └── test_ui.py # UI тесты
└── postman/
└── Kinopoisk Diploma.postman_collection.json # Коллекция Postman