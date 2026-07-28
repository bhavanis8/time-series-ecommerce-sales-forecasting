import logging
import sys

# Create logger
logger = logging.getLogger("ecommerce_app")

# Prevent duplicate handlers if imported multiple times
if not logger.handlers:
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)

    logger.addHandler(console_handler)

logger.propagate = False