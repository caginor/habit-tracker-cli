# Habit Tracker CLI

Консольный трекер привычек на Python.

Проект позволяет хранить привычки в JSON, фильтровать их,
анализировать выполнение и получать статистику.

## Возможности

- Загрузка привычек из JSON.
- Проверка входных данных.
- Фильтрация по категории, серии и частоте.
- Последовательное применение фильтров.
- Расчёт текущей серии и выполнения недельной цели.
- Сохранение результатов в JSON.
- Журналирование в консоль и файл.
- Автоматическое тестирование.

## Установка

Требуется Python 3.10 или новее.

```bash
python -m pip install -r requirements.txt
```

## Запуск

Обработка привычек:

```bash
python main.py -i data/habits.json -o data/output.json --mode process
```

Анализ:

```bash
python main.py -i data/habits.json -o data/output_analyze.json --mode analyze
```

Статистика:

```bash
python main.py -i data/habits.json -o data/output_stats.json --mode stats
```

Фильтрация:

```bash
python main.py -i data/habits.json --category здоровье --min-streak 2
```

## Аргументы

| Аргумент | Назначение |
|---|---|
| `-i`, `--input` | Входной JSON-файл |
| `-o`, `--output` | Выходной JSON-файл |
| `--mode` | Режим process, analyze или stats |
| `--category` | Категория привычки |
| `--min-streak` | Минимальная серия дней |
| `--min-frequency` | Минимум выполнений за 7 дней |
| `--verbose` | Подробное логирование |

По умолчанию результат сохраняется в `data/output.json`.
Журнал записывается в `data/tracker.log`.

## Формат данных

```json
[
  {
    "name": "Чтение",
    "category": "учёба",
    "goal_per_week": 5,
    "dates": ["2026-12-01", "2026-12-02"]
  }
]
```

Дата указывается в формате ГГГГ-ММ-ДД.
Недельная цель должна быть положительным целым числом.

Текущая серия считается до сегодняшнего или вчерашнего дня.
Частота считается за последние семь календарных дней,
включая сегодняшний. Повторяющиеся даты учитываются один раз.

Процент выполнения цели может превышать 100%.

## Структура

- `main.py` — консольный интерфейс.
- `data/` — входные данные и результаты.
- `src/habittracker/analyzers/` - трекер и статистика.
- `src/habittracker/factories/` - фабрики фильтров.
- `src/habittracker/pipeline/` - конвейер.
- `src/habittracker/decorators/` - декораторы.
- `src/habittracker/logger.py` - настройка журнала.
- `tests/` - автоматические тесты.

## Тестирование

```bash
python -m pytest tests/ -v
```

## Покрытие кода

```bash
python -m coverage run --source=src/habittracker -m pytest tests/
python -m coverage report -m
```

## Профилирование

```bash
python profile_check.py
```

## Автор

Шутылев Михаил Антонович

Группа: ИКНТ ИТ-1
