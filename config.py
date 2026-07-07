"""Application configuration loaded from environment variables."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv


class ConfigError(Exception):
    """Raised when required configuration is missing or invalid."""


@dataclass
class Config:
    """Runtime configuration for the LinkedIn Job Bot."""

    linkedin_email: str
    linkedin_password: str
    gmail_email: str
    gmail_app_password: str
    search_keyword: str
    resume_path: str


def _require(value: str | None, name: str) -> str:
    """Return the value if present, otherwise raise ConfigError."""
    if not value or not value.strip():
        raise ConfigError(f"Missing required environment variable: {name}")
    return value.strip()


def load_config() -> Config:
    """Load configuration from the environment and return a Config instance."""
    load_dotenv()

    return Config(
        linkedin_email=_require(os.getenv("LINKEDIN_EMAIL"), "LINKEDIN_EMAIL"),
        linkedin_password=_require(os.getenv("LINKEDIN_PASSWORD"), "LINKEDIN_PASSWORD"),
        gmail_email=os.getenv("GMAIL_EMAIL", ""),
        gmail_app_password=os.getenv("GMAIL_APP_PASSWORD", ""),
        search_keyword=os.getenv("SEARCH_KEYWORD", "Java Developer Contract"),
        resume_path=os.getenv("RESUME_PATH", "resume/resume.pdf"),
    )
