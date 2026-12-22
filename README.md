# Тестирование Kinopoisk API Unofficial

Документация: https://romamitchikskypro.yonote.ru/share/f1a5ffe5-0737-4339-9660-cecac190fe91

## Установка
pip install -r requirements.txt

## Настройка
Создайте файл .env:
API_KEY=ваш_ключ
BASE_URL=https://kinopoiskapiunofficial.tech

## Запуск тестов
pytest -v --alluredir=allure-results

## Отчёт Allure
allure serve allure-results

Автор: before1998