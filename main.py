"""Entry point for the LinkedIn Job Bot application."""

import sys

from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import sync_playwright

from config import ConfigError, load_config
from linkedin import login, search_jobs
from gmail import send_email
from utils import setup_logging


def run_login() -> None:
    """Load configuration and perform LinkedIn login."""
    logger = setup_logging()

    try:
        config = load_config()
        logger.info("Configuration loaded successfully.")

        logger.info("Launching Chromium in headed mode...")
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=False)
            try:
                page = browser.new_page()

                login(
                    page,
                    config.linkedin_email,
                    config.linkedin_password,
                    logger,
                )

                search_jobs(
                    page,
                    config.search_keyword,
                    logger,
                )
                import os

                if os.path.exists(config.resume_path):
                    logger.info("Resume found: %s", config.resume_path)
                else:
                    logger.warning("Resume not found: %s", config.resume_path)
                send_email(
                    config.gmail_email,
                    config.gmail_app_password,
                    "LinkedIn Job Bot Results",
                    (
                        f"LinkedIn Job Bot completed successfully.\n\n"
                        f"Keyword: {config.search_keyword}\n\n"
                        f"Resume Path: {config.resume_path}\n\n"
                        f"Please see output/jobs.csv for extracted jobs."
                    ),
                )

                logger.info("Email sent successfully.")
                page.wait_for_timeout(3_000)

                
            finally:
                browser.close()
                logger.info("Browser closed.")

    except ConfigError as exc:
        logger.error("Configuration error: %s", exc)
        sys.exit(1)
    except PlaywrightError as exc:
        logger.error("Playwright error: %s", exc)
        sys.exit(1)
    except (RuntimeError, TimeoutError) as exc:
        logger.error("Login error: %s", exc)
        sys.exit(1)
    except Exception as exc:
        logger.error("Unexpected error: %s", exc)
        sys.exit(1)


def main() -> None:
    """Run LinkedIn login."""
    run_login()


if __name__ == "__main__":
    main()
