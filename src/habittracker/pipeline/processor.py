"""Последовательная обработка привычек."""
import logging

logger = logging.getLogger(__name__)


class HabitPipeline:
    """Конвейер фильтров."""

    def __init__(self, filters):
        self._filters = list(filters)

    def process(self, habits):
        """Применяет фильтры слева направо."""
        result = list(habits)

        for filt in self._filters:
            result = filt(result)

            logger.debug(
                "%s: осталось %d",
                filt.__name__,
                len(result)
            )

        return result

    def __len__(self):
        return len(self._filters)

    def __iter__(self):
        return iter(self._filters)