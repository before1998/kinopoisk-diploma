import pytest
import json
import requests
from typing import Dict, Any


@pytest.fixture(scope="session")
def config() -> Dict[str, Any]:
    """Загрузка конфигурации из config.json"""
    with open("config.json", "r", encoding="utf-8-sig") as file:
        return json.load(file)


@pytest.fixture(scope="session")
def api_client(config: Dict[str, Any]) -> requests.Session:
    """Создание сессии для API-запросов с заголовками"""
    session = requests.Session()
    session.base_url = config["api"]["base_url"]
    session.headers.update({
        "X-API-KEY": config["api"]["api_key"],
        "Content-Type": "application/json"
    })
    return session


@pytest.fixture(scope="session")
def base_url(config: Dict[str, Any]) -> str:
    """Получение base_url из конфига"""
    return config["api"]["base_url"]