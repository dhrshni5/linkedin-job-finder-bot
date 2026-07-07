"""Shared utility functions for logging, paths, and screenshots."""

import logging
import sys
from pathlib import Path


def setup_logging(log_dir: str = "logs") -> logging.Logger:
    """Configure and return the application logger with console and file output."""
    Path(log_dir).mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("linkedin_job_bot")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        console_formatter = logging.Formatter("[%(levelname)s] %(message)s")
        file_formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(console_formatter)

        file_handler = logging.FileHandler(Path(log_dir) / "app.log", encoding="utf-8")
        file_handler.setFormatter(file_formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger


def ensure_dir(path: str) -> Path:
    """Create the directory if it does not exist and return its Path."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def save_screenshot(page: object, output_dir: str = "screenshots", name: str = "capture") -> Path:
    """Save a Playwright page screenshot to the screenshots directory."""
    raise NotImplementedError
