"""Тесты трекера и статистики."""
from datetime import date

import pytest

from habittracker import HabitTracker, compute_stats
from habittracker.factories import create_category_filter


def make_habits():
    return [
        {
            "name": "Чтение",
            "category": "учёба",
            "goal_per_week": 5,
            "dates": [date.today().isoformat()]
        },
        {
            "name": "Зарядка",
            "category": "здоровье",
            "goal_per_week": 7,
            "dates": []
        }
    ]


def test_create_tracker():
    tracker = HabitTracker.from_habits_list(make_habits())

    assert len(tracker) == 2
    assert len(list(tracker)) == 2
    assert "Чтение" in str(tracker)


def test_tracker_filter():
    tracker = HabitTracker.from_habits_list(make_habits())
    tracker(create_category_filter("учёба"))

    assert len(tracker) == 1
    assert tracker.habits[0]["name"] == "Чтение"
    assert tracker.history() == ["filt"]


def test_habits_copy():
    tracker = HabitTracker.from_habits_list(make_habits())
    habits = tracker.habits
    habits.clear()

    assert len(tracker) == 2


def test_invalid_list():
    with pytest.raises(ValueError):
        HabitTracker.from_habits_list({})


def test_invalid_fields():
    with pytest.raises(ValueError):
        HabitTracker.from_habits_list([{"name": "Тест"}])


def test_invalid_goal():
    habits = make_habits()
    habits[0]["goal_per_week"] = 0

    with pytest.raises(ValueError):
        HabitTracker.from_habits_list(habits)


def test_invalid_date():
    habits = make_habits()
    habits[0]["dates"] = ["не дата"]

    with pytest.raises(ValueError):
        HabitTracker.from_habits_list(habits)


def test_compute_stats():
    stats = compute_stats(make_habits())

    assert stats["count"] == 2
    assert stats["longest_streak"] == 1
    assert stats["average_percent"] == 10.0
    assert stats["by_category"] == {
        "учёба": 1,
        "здоровье": 1
    }


def test_empty_stats():
    stats = compute_stats([])

    assert stats["count"] == 0
    assert stats["longest_streak"] == 0
    assert stats["average_percent"] == 0
    assert stats["habits"] == []