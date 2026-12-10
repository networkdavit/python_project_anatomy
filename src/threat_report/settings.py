"""Чтение .env (python-dotenv) и YAML-конфигурации (pyyaml)."""

import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

# Загружает пары ключ-значение из .env в os.environ.
# override=False (по умолчанию): уже заданные переменные окружения не перезаписываются.
load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[2]  # корень репозитория

# Секрет — только из окружения, значение по умолчанию не задаётся намеренно:
# лучше остановиться на старте с KeyError, чем уйти в работу с пустым токеном
API_TOKEN = os.environ["TI_API_TOKEN"]
API_URL = os.getenv("TI_API_URL", "https://api.example.com/v1")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")


def load_config(path: Path | None = None) -> dict:
    """Читает YAML-конфигурацию проекта."""
    path = path or BASE_DIR / "config" / "sources.yaml"
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)  # safe_load безопасен для внешних данных
