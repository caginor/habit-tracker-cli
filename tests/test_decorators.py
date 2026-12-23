"""Тесты декораторов."""
from habittracker.decorators import (
    log_calls,
    count_calls,
    measure_time,
)


def test_count_calls():
    @count_calls
    def add(a, b):
        return a + b

    assert add(2, 3) == 5
    assert add(4, 5) == 9
    assert add.call_count == 2


def test_log_calls(caplog):
    @log_calls
    def hello():
        return "Привет"

    with caplog.at_level("INFO"):
        assert hello() == "Привет"

    assert "Вызов hello" in caplog.text


def test_measure_time(caplog):
    @measure_time
    def multiply(a, b):
        return a * b

    with caplog.at_level("DEBUG"):
        assert multiply(3, 4) == 12

    assert "multiply" in caplog.text