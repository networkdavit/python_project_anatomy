"""Логика анализа: чистые функции без ввода-вывода."""

from collections.abc import Iterable


def find_suspicious(events: Iterable[dict], max_attempts: int = 5) -> list[dict]:
    """Возвращает события с превышением числа неудачных попыток входа."""
    return [
        event
        for event in events
        if event["status"] == "failed" and int(event["attempts"]) > max_attempts
    ]
