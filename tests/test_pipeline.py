"""Тесты конвейера."""
from habittracker import HabitPipeline
from habittracker.factories import create_category_filter


def test_pipeline():
    habits = [
        {"name": "Чтение", "category": "учёба"},
        {"name": "Спорт", "category": "здоровье"}
    ]

    pipeline = HabitPipeline([
        create_category_filter("учёба")
    ])

    result = pipeline.process(habits)

    assert result == [habits[0]]
    assert len(pipeline) == 1
    assert len(list(pipeline)) == 1


def test_empty_pipeline():
    habits = [{"name": "Чтение"}]
    pipeline = HabitPipeline([])

    assert pipeline.process(habits) == habits
    assert len(pipeline) == 0