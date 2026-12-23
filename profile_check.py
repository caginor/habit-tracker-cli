"""Профилирование трекера привычек."""
import cProfile
import io
import pstats
import sys
import timeit
from pathlib import Path

BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "src"))

from habittracker import HabitTracker, HabitPipeline, compute_stats
from habittracker.factories import (
    create_category_filter,
    streak,
    frequency,
)

DATA = BASE / "data" / "habits.json"


def process_mode():
    """Обработка привычек."""
    tracker = HabitTracker.from_json(DATA)
    pipeline = HabitPipeline([
        create_category_filter("здоровье")
    ])
    return pipeline.process(tracker.habits)


def analyze_mode():
    """Анализ привычек."""
    tracker = HabitTracker.from_json(DATA)
    stats = compute_stats(tracker.habits)

    return {
        "count": stats["count"],
        "by_category": stats["by_category"],
        "habits": stats["habits"]
    }


def stats_mode():
    """Общая статистика."""
    tracker = HabitTracker.from_json(DATA)
    stats = compute_stats(tracker.habits)

    return {
        "count": stats["count"],
        "longest_streak": stats["longest_streak"],
        "average_percent": stats["average_percent"]
    }


def main():
    print("cProfile: топ-5 по суммарному времени")

    profiler = cProfile.Profile()
    profiler.enable()

    process_mode()
    analyze_mode()
    stats_mode()

    profiler.disable()

    stream = io.StringIO()
    pstats.Stats(profiler, stream=stream).sort_stats(
        "cumulative"
    ).print_stats(5)

    print(stream.getvalue())

    print("Время режимов")

    modes = [
        ("process", process_mode),
        ("analyze", analyze_mode),
        ("stats", stats_mode)
    ]

    for name, func in modes:
        seconds = timeit.timeit(func, number=100)
        print(f"{name}: {seconds:.6f} с / 100 запусков")

    print("\nВремя отдельных функций")

    habits = HabitTracker.from_json(DATA).habits

    if not habits:
        print("Нет привычек для измерения.")
        return

    habit = habits[0]

    for name, func in [
        ("streak", streak),
        ("frequency", frequency)
    ]:
        seconds = timeit.timeit(
            lambda: func(habit),
            number=10000
        )
        print(f"{name}: {seconds:.6f} с / 10000 вызовов")


if __name__ == "__main__":
    main()