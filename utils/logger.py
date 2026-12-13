"""Logger configuration writing execution logs to reports/automation.log."""

import logging
import os


def get_logger(name: str) -> logging.Logger:
    """Return a configured logger writing to reports/automation.log."""
    log_folder = "reports"
    os.makedirs(log_folder, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        file_handler = logging.FileHandler(
            os.path.join(log_folder, "automation.log"),
            mode="a",
            encoding="utf-8",
        )
        formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(message)s")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
