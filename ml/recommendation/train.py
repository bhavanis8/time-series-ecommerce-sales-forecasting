import logging
import sys


def setup_logger() -> logging.Logger:
    """
    Configure and return the project logger.
    """

    logger = logging.getLogger("ecommerce_logger")

    if logger.hasHandlers():
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

    logger.propagate = False

    return logger


logger = setup_logger()