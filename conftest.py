import pytest
import json
import os
import requests
from dotenv import load_dotenv
from typing import Dict, Any

# Загружаем переменные из .env
load_dotenv()


@pytest.fixture(scope="session")
def config() -> Dict[str, Any]:
    """Загрузка конфигурации из переменных окружения и config.json"""
    with open("config.json", "r", encoding="utf-8-sig") as file:
        json_config = json.load(file)
    
    # Переопределяем api_key из .env (приоритет у .env)
    api_key = os.getenv("API_KEY") or json_config["api"]["api_key"]
    base_url = os.getenv("BASE_URL") or json_config["api"]["base_url"]
    
    return {
        "api": {
            "base_url": base_url,
            "api_key": api_key
        },
        "ui": {
            "base_url": os.getenv("UI_URL") or json_config["ui"]["base_url"],
            "browser": json_config["ui"].get("browser", "chrome")
        }
    }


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