"""Пакет threat_report: сбор и анализ событий безопасности."""

__version__ = "1.2.0"

# Реэкспорт: позволяет писать `from threat_report import find_suspicious`
# вместо `from threat_report.analyzer import find_suspicious`
from threat_report.analyzer import find_suspicious
from threat_report.collector import load_events

__all__ = ["find_suspicious", "load_events", "__version__"]
