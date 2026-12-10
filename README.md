# threat-report

Учебный проект: сбор событий безопасности из CSV/HTTP-источников, отбор подозрительных
событий по порогам и отправка сводки в API. Собран по мотивам урока
«Анатомия Python-проекта» — демонстрирует типовую структуру:
точка входа, модули, импорты, requirements.txt и конфигурация.

## Структура

```
threat-report/
├── README.md              # этот файл
├── requirements.txt       # внешние зависимости
├── pyproject.toml         # метаданные проекта и консольная команда
├── .gitignore             # .env, .venv/, кэш не попадают в репозиторий
├── .env.example           # шаблон переменных окружения
├── Makefile               # готовые команды: make run, make test
├── config/
│   └── sources.yaml       # список источников и пороги
├── data/
│   └── sample_logs.csv    # пример входных данных
├── src/
│   └── threat_report/
│       ├── __init__.py    # пакет, версия, реэкспорты
│       ├── __main__.py    # точка входа: python -m threat_report
│       ├── settings.py    # чтение .env и config/sources.yaml
│       ├── collector.py   # чтение событий
│       ├── analyzer.py    # логика анализа (без ввода-вывода)
│       └── report.py      # отправка результата в API
└── tests/
    ├── test_collector.py
    └── test_analyzer.py
```

## Запуск

Компоновка — src-layout: проект нужно установить в окружение
(пакет `threat_report` лежит внутри `src/` и сам по себе из корня не импортируется).

```bash
# 1. Виртуальное окружение
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows PowerShell

# 2. Установка проекта и зависимостей
python -m pip install -e .
python -m pip install -r requirements.txt

# 3. Переменные окружения: скопировать шаблон и заполнить
cp .env.example .env
# Windows: copy .env.example .env
# TI_API_TOKEN обязателен — без него программа остановится с KeyError (намеренно)

# 4. Запуск
python -m threat_report data/sample_logs.csv
# либо консольная команда, объявленная в pyproject.toml:
threat-report data/sample_logs.csv
```

## Тесты

```bash
pytest
```

## Компоненты

- `collector.py` — чтение событий из CSV (`load_events`)
- `analyzer.py` — отбор подозрительных событий по порогам (`find_suspicious`)
- `report.py` — отправка сводки в API (`send`)
- `settings.py` — чтение `.env` (python-dotenv) и `config/sources.yaml` (pyyaml)

## Конфигурация

- `.env`: `TI_API_TOKEN` (обязателен), `TI_API_URL`, `LOG_LEVEL`, `REPORT_DIR`
- `config/sources.yaml`: список источников, таймауты, пороги (`failed_logins`, `window_minutes`)
