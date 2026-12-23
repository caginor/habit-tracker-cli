"""Фабрики фильтров привычек."""
from datetime import date, timedelta


def streak(habit, today=None):
    """Текущая серия дней подряд до сегодня или вчера."""
    day = today or date.today()
    days = set(habit["dates"])

    if day.isoformat() not in days:
        day -= timedelta(days=1)

    count = 0

    while day.isoformat() in days:
        count += 1
        day -= timedelta(days=1)

    return count


def frequency(habit, today=None):
    """Количество выполнений за последние семь дней."""
    day = today or date.today()
    start = day - timedelta(days=6)

    return sum(
        start <= date.fromisoformat(d) <= day
        for d in set(habit["dates"])
    )


def create_streak_filter(min_streak):
    """Фильтр по длине текущей серии."""
    def filt(items):
        return [
            h for h in items
            if streak(h) >= min_streak
        ]

    return filt


def create_frequency_filter(min_per_week):
    """Фильтр по числу выполнений за неделю."""
    def filt(items):
        return [
            h for h in items
            if frequency(h) >= min_per_week
        ]

    return filt


def create_category_filter(category):
    """Фильтр по категории."""
    def filt(items):
        return [
            h for h in items
            if h["category"] == category
        ]

    return filt


def create_pipeline(filters):
    """Создаёт функцию последовательного применения фильтров."""
    def pipeline(items):
        for filt in filters:
            items = filt(items)

        return items

    return pipeline