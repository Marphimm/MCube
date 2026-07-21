from __future__ import annotations

import logging
from pathlib import Path


class Logger:
    """
    Centralized logger for the MCube application.
    """

    def __init__(self) -> None:

        log_directory = Path("logs")
        log_directory.mkdir(exist_ok=True)

        self._logger = logging.getLogger("MCube")

        if self._logger.handlers:
            return

        self._logger.setLevel(logging.INFO)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(message)s"
        )

        file_handler = logging.FileHandler(
            log_directory / "mcube.log",
            encoding="utf-8",
        )

        console_handler = logging.StreamHandler()

        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)

        self._logger.addHandler(file_handler)
        self._logger.addHandler(console_handler)

    def info(self, message: str) -> None:
        self._logger.info(message)

    def warning(self, message: str) -> None:
        self._logger.warning(message)

    def error(self, message: str) -> None:
        self._logger.error(message)

    def critical(self, message: str) -> None:
        self._logger.critical(message)