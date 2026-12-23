"""Интеграционные тесты консольного интерфейса."""
import json
import subprocess
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def run_cli(*args):
    """Запускает программу с аргументами."""
    return subprocess.run(
        [sys.executable, str(BASE / "main.py"), *args],
        cwd=BASE,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )


def test_process_mode(tmp_path):
    output = tmp_path / "process.json"

    result = run_cli(
        "-i", "data/habits.json",
        "-o", str(output),
        "--mode", "process"
    )

    assert result.returncode == 0
    assert output.exists()

    data = json.loads(output.read_text(encoding="utf-8"))

    assert isinstance(data, list)
    assert len(data) == 3


def test_analyze_mode(tmp_path):
    output = tmp_path / "analyze.json"

    result = run_cli(
        "-i", "data/habits.json",
        "-o", str(output),
        "--mode", "analyze"
    )

    assert result.returncode == 0

    data = json.loads(output.read_text(encoding="utf-8"))

    assert data["count"] == 3
    assert "habits" in data
    assert "by_category" in data


def test_stats_mode(tmp_path):
    output = tmp_path / "stats.json"

    result = run_cli(
        "-i", "data/habits.json",
        "-o", str(output),
        "--mode", "stats"
    )

    assert result.returncode == 0

    data = json.loads(output.read_text(encoding="utf-8"))

    assert data["count"] == 3
    assert "longest_streak" in data
    assert "average_percent" in data


def test_missing_file(tmp_path):
    result = run_cli(
        "-i", str(tmp_path / "missing.json")
    )

    assert result.returncode == 1


def test_invalid_json(tmp_path):
    input_file = tmp_path / "invalid.json"
    input_file.write_text("{invalid}", encoding="utf-8")

    result = run_cli("-i", str(input_file))

    assert result.returncode == 2


def test_category_filter(tmp_path):
    output = tmp_path / "filtered.json"

    result = run_cli(
        "-i", "data/habits.json",
        "-o", str(output),
        "--category", "здоровье"
    )

    assert result.returncode == 0

    data = json.loads(output.read_text(encoding="utf-8"))

    assert len(data) == 2
    assert all(
        habit["category"] == "здоровье"
        for habit in data
    )


def test_invalid_mode():
    result = run_cli(
        "-i", "data/habits.json",
        "--mode", "unknown"
    )

    assert result.returncode == 2


def test_negative_streak():
    result = run_cli(
        "-i", "data/habits.json",
        "--min-streak", "-1"
    )

    assert result.returncode == 2