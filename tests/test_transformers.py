"""Тесты фабрик фильтров."""
from datetime import date

from habittracker.factories import (
    streak,
    frequency,
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
    create_pipeline,
)


def test_streak():
    habit = {
        "dates": [
            "2026-12-01",
            "2026-12-02",
            "2026-12-03"
        ]
    }

    assert streak(habit, date(2026, 12, 3)) == 3
    assert streak(habit, date(2026, 12, 4)) == 3
    assert streak(habit, date(2026, 12, 5)) == 0


def test_frequency():
    habit = {
        "dates": [
            "2026-11-25",
            "2026-11-27",
            "2026-12-01",
            "2026-12-01",
            "2026-12-04"
        ]
    }

    assert frequency(habit, date(2026, 12, 3)) == 2


def test_category_filter():
    habits = [
        {"name": "Чтение", "category": "учёба"},
        {"name": "Спорт", "category": "здоровье"}
    ]

    result = create_category_filter("учёба")(habits)

    assert len(result) == 1
    assert result[0]["name"] == "Чтение"


def test_streak_filter():
    habit = {
        "name": "Чтение",
        "category": "учёба",
        "dates": []
    }

    assert create_streak_filter(1)([habit]) == []
    assert create_streak_filter(0)([habit]) == [habit]


def test_frequency_filter():
    habit = {
        "name": "Чтение",
        "category": "учёба",
        "dates": []
    }

    assert create_frequency_filter(1)([habit]) == []
    assert create_frequency_filter(0)([habit]) == [habit]


def test_factory_pipeline():
    habits = [
        {"name": "Чтение", "category": "учёба"},
        {"name": "Спорт", "category": "здоровье"}
    ]

    pipeline = create_pipeline([
        create_category_filter("учёба")
    ])

    assert pipeline(habits) == [habits[0]]