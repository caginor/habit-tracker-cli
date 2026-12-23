"""Класс и функции для работы с привычками."""
import json
from collections import Counter
from datetime import date
from pathlib import Path

from src.habittracker.factories.transformers import streak, frequency


class HabitTracker:
    """Хранит привычки и применяет фильтры."""

    def __init__(self, habits):
        self._habits = list(habits)
        self._history = []

    @classmethod
    def from_json(cls, path):
        """Создаёт трекер из JSON-файла."""
        data = Path(path).read_text(encoding="utf-8")
        return cls.from_habits_list(json.loads(data))

    @classmethod
    def from_habits_list(cls, habits):
        """Проверяет данные и создаёт трекер."""
        if not isinstance(habits, list):
            raise ValueError("Ожидается список привычек")

        for h in habits:
            if not isinstance(h, dict) or not all(
                k in h for k in (
                    "name", "category",
                    "dates", "goal_per_week"
                )
            ):
                raise ValueError("Неверные поля привычки")

            if not isinstance(h["name"], str) or not isinstance(
                h["category"], str
            ):
                raise ValueError("Неверное имя или категория")

            if (
                not isinstance(h["dates"], list)
                or type(h["goal_per_week"]) is not int
                or h["goal_per_week"] <= 0
            ):
                raise ValueError("Неверные даты или цель")

            for d in h["dates"]:
                if not isinstance(d, str):
                    raise ValueError("Неверная дата")

                date.fromisoformat(d)

        return cls(habits)

    def __call__(self, filt):
        self._habits = filt(self._habits)
        self._history.append(filt.__name__)
        return self

    def __len__(self):
        return len(self._habits)

    def __str__(self):
        return "Привычки: " + ", ".join(
            h["name"] for h in self._habits
        )

    def __iter__(self):
        return iter(self._habits)

    @property
    def habits(self):
        """Возвращает копию списка привычек."""
        return list(self._habits)

    def history(self):
        """Возвращает историю фильтров."""
        return list(self._history)


def compute_stats(habits):
    """Считает серии, выполнение целей и категории."""
    habits = list(habits)
    rows = []

    for h in habits:
        count = frequency(h)

        rows.append({
            "name": h["name"],
            "streak": streak(h),
            "percent": round(
                100 * count / h["goal_per_week"], 2
            )
        })

    return {
        "count": len(rows),
        "longest_streak": max(
            (r["streak"] for r in rows),
            default=0
        ),
        "average_percent": round(
            sum(r["percent"] for r in rows) / len(rows), 2
        ) if rows else 0,
        "by_category": dict(
            Counter(h["category"] for h in habits)
        ),
        "habits": rows
    }