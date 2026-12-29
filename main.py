"""Консольный интерфейс трекера привычек."""
import argparse
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "src"))

from habittracker import HabitTracker, HabitPipeline, compute_stats
from habittracker.decorators import log_calls, count_calls, measure_time
from habittracker.factories import (
    create_category_filter,
    create_streak_filter,
    create_frequency_filter,
)
from habittracker.logger import setup_logging


def non_negative(value):
    """Проверяет неотрицательное целое число."""
    number = int(value)

    if number < 0:
        raise argparse.ArgumentTypeError(
            "Значение должно быть неотрицательным"
        )

    return number


def build_parser():
    """Создаёт парсер аргументов."""
    parser = argparse.ArgumentParser(
        description="Консольный трекер привычек"
    )

    parser.add_argument(
        "-i", "--input",
        required=True,
        help="Путь к исходному JSON"
    )
    parser.add_argument(
        "-o", "--output",
        default="data/output.json",
        help="Путь к результату"
    )
    parser.add_argument(
        "--mode",
        choices=["process", "analyze", "stats"],
        default="process"
    )
    parser.add_argument("--category", help="Категория")
    parser.add_argument(
        "--min-streak", type=non_negative,
        help="Минимальная серия"
    )
    parser.add_argument(
        "--min-frequency", type=non_negative,
        help="Минимум выполнений за неделю"
    )
    parser.add_argument(
        "--verbose", action="store_true",
        help="Подробный журнал"
    )

    return parser


def build_filters(args):
    """Создаёт фильтры по аргументам."""
    filters = []

    if args.category is not None:
        filters.append(create_category_filter(args.category))

    if args.min_streak is not None:
        filters.append(create_streak_filter(args.min_streak))

    if args.min_frequency is not None:
        filters.append(
            create_frequency_filter(args.min_frequency)
        )

    return filters

@log_calls
@count_calls
@measure_time
def run(args):
    """Выполняет выбранный режим."""
    tracker = HabitTracker.from_json(args.input)
    pipeline = HabitPipeline(build_filters(args))
    habits = pipeline.process(tracker.habits)

    if args.mode == "process":
        result = habits

    elif args.mode == "analyze":
        stats = compute_stats(habits)
        result = {
            "count": stats["count"],
            "by_category": stats["by_category"],
            "habits": stats["habits"]
        }

    else:
        stats = compute_stats(habits)
        result = {
            "count": stats["count"],
            "longest_streak": stats["longest_streak"],
            "average_percent": stats["average_percent"]
        }

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    return result


def main():
    """Точка входа программы."""
    args = build_parser().parse_args()
    logger = setup_logging(
        BASE / "data" / "tracker.log",
        args.verbose
    )

    try:
        run(args)
    except FileNotFoundError as error:
        logger.error("Файл не найден: %s", error)
        return 1
    except ValueError as error:
        logger.error("Ошибка обработки данных: %s", error)
        return 2
    except OSError as error:
        logger.error("Ошибка ввода-вывода: %s", error)
        return 3

    logger.info("Результат сохранён: %s", args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())