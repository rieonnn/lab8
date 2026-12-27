# Лабораторная работа № 8 — CI

Проект демонстрирует автоматическую проверку Python-приложения с помощью GitHub Actions.

## Структура

- `app/discount.py` — функция расчёта итоговой цены.
- `tests/test_discount.py` — пять тестов по заданным граничным значениям.
- `requirements.txt` — инструменты с фиксированными версиями.
- `pyproject.toml` — настройка пути импорта для pytest.
- `.github/workflows/ci.yml` — три job: lint, tests и audit.

## Локальный запуск

```bash
python -m pip install -r requirements.txt
ruff check .
pytest
pip-audit -r requirements.txt
```

Workflow запускается при `push` в `main` и при `pull_request`.
