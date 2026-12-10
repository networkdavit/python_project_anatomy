"""Отправка результата в API."""

import requests


def send(items: list[dict], url: str, token: str, timeout: int = 30) -> int:
    """Отправляет сводку в API и возвращает HTTP-код ответа."""
    response = requests.post(
        url,
        json={"items": items},
        headers={"Authorization": f"Bearer {token}"},
        timeout=timeout,  # таймаут обязателен: запрос без него может висеть бесконечно
    )
    return response.status_code
