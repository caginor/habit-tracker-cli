"""Настройка журнала."""
import logging
from pathlib import Path


def setup_logging(log_file, verbose=False):
    """Выводит сообщения в консоль и файл."""
    log_file = Path(log_file)
    log_file.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    logger = logging.getLogger("habittracker")
    logger.propagate = False

    logger.setLevel(
        logging.DEBUG if verbose else logging.INFO
    )

    for handler in logger.handlers[:]:
        logger.removeHandler(handler)
        handler.close()

    formatter = logging.Formatter(
        "%(asctime)s %(levelname)s %(message)s"
    )

    for handler in (
        logging.StreamHandler(),
        logging.FileHandler(log_file, encoding="utf-8")
    ):
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger