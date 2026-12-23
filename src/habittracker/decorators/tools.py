"""Декораторы функций."""
import logging
from functools import wraps
from time import perf_counter

logger = logging.getLogger(__name__)


def log_calls(func):
    """Записывает вызовы в журнал."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        logger.info("Вызов %s", func.__name__)
        return func(*args, **kwargs)

    return wrapper


def count_calls(func):
    """Считает вызовы."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def measure_time(func):
    """Измеряет время работы функции."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)

        logger.debug(
            "%s: %.6f с",
            func.__name__,
            perf_counter() - start
        )

        return result

    return wrapper