"""Чтение событий из CSV-источников."""

import csv
from pathlib import Path


def load_events(path: str | Path) -> list[dict]:
    """Читает события из CSV и возвращает список словарей."""
    events = []
    with open(path, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            events.append(row)
    return events
