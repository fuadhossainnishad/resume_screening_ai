import sys
from loguru import logger
from src.core.config import settings


def setup_logging() -> None:
    logger.remove()

    logger.add(
        sys.stdout,
        level=settings.LOG_LEVEL,
        format="{time} | {level} | {message}",
        serialize=False,
    )
    