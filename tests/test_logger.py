"""Тесты настройки журнала."""
from habittracker.logger import setup_logging


def test_setup_logging(tmp_path):
    log_file = tmp_path / "test.log"
    logger = setup_logging(log_file, verbose=True)

    try:
        logger.info("Проверка журнала")
        logger.debug("Подробное сообщение")

        assert log_file.exists()

        content = log_file.read_text(encoding="utf-8")

        assert "Проверка журнала" in content
        assert "Подробное сообщение" in content
    finally:
        for handler in logger.handlers[:]:
            logger.removeHandler(handler)
            handler.close()