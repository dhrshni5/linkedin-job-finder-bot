"""LinkedIn browser automation via Playwright."""
import pandas as pd
import logging
import time
from typing import Any

from playwright.sync_api import Frame, Locator, Page, TimeoutError as PlaywrightTimeoutError

LINKEDIN_LOGIN_URL = "https://www.linkedin.com/login"
SELECTOR_TIMEOUT_MS = 60_000

LOGIN_FORM_SELECTOR = (
    "form.login__form, form#login-form, form[action*='login'], "
    "form:has(input[type='email']), form:has(input[autocomplete*='username']), "
    "form:has(input[type='password'])"
)

EMAIL_FIELD_SELECTORS = (
    'input[type="email"]',
    'input[autocomplete*="username"]',
)

PASSWORD_FIELD_SELECTORS = (
    'input[type="password"]',
    'input[autocomplete="current-password"]',
)

SUBMIT_BUTTON_SELECTOR = "button[type='submit']"


def login(page: Page, email: str, password: str, logger: logging.Logger) -> None:
    """Authenticate with LinkedIn using the provided credentials."""
    page.set_default_timeout(SELECTOR_TIMEOUT_MS)

    logger.info("Opening LinkedIn login page...")
    page.goto(LINKEDIN_LOGIN_URL, wait_until="domcontentloaded", timeout=SELECTOR_TIMEOUT_MS)

    input("Wait until the LinkedIn email/password form is visible, then press Enter.")

    page.wait_for_timeout(10_000)
    logger.info("Current page URL: %s", page.url)
    logger.info("Current page title: %s", page.title())
    logger.info(
        "Email fields found: %s",
        page.locator('input[type="email"]').count()
    )

    logger.info(
        "Password fields found: %s",
        page.locator('input[type="password"]').count()
    )

    logger.info("Entering credentials...")
    login_context, login_form = _wait_for_login_form(page, logger)

    email_input = _locate_login_field(
        login_context, login_form, EMAIL_FIELD_SELECTORS, logger, "email"
    )
    password_input = _locate_login_field(
        login_context, login_form, PASSWORD_FIELD_SELECTORS, logger, "password"
    )

    email_input.fill(email)
    password_input.fill(password)

    logger.info("Attempting login via Enter key...")

    password_input.press("Enter")

    logger.info(
        "Submit buttons found: %s",
        page.locator("button").count()
    )

    _wait_for_login(page)
    logger.info("Login successful.")

    #input("Login successful. Capture Screenshot 06, then press Enter to close the browser...")

def _wait_for_login_form(page: Page, logger: logging.Logger) -> tuple[Page | Frame, Locator]:
    """Use the main page directly as the login context."""

    logger.info("Using main page as login context.")

    return page, page.locator("body")


def _locate_login_field(
    context: Page | Frame,
    login_form: Locator,
    selectors: tuple[str, ...],
    logger: logging.Logger,
    field_name: str,
) -> Locator:
    """Locate the first visible login field."""

    search_targets = (
        ("login form", login_form),
        ("page context", context.locator("body")),
    )

    for selector in selectors:
        for target_name, target in search_targets:

            candidates = target.locator(selector)
            match_count = candidates.count()

            logger.info(
                "Number of matching %s fields found: %d (selector: %s, context: %s)",
                field_name,
                match_count,
                selector,
                target_name,
            )

            for i in range(match_count):
                field = candidates.nth(i)

                try:
                    if field.is_visible(timeout=2000):
                        logger.info(
                            "%s field successfully located (selector: %s, match #%d)",
                            field_name.capitalize(),
                            selector,
                            i + 1,
                        )
                        return field

                except Exception:
                    continue

    raise TimeoutError(
        f"{field_name.capitalize()} field not found using available selectors."
    )


def _wait_for_login(page: Page, timeout_ms: int = SELECTOR_TIMEOUT_MS) -> None:
    """Wait until LinkedIn shows a logged-in state or a login error."""
    deadline = time.time() + (timeout_ms / 1000)

    while time.time() < deadline:
        page.wait_for_timeout(2_000)

        if _has_login_error(page):
            raise RuntimeError("Login failed: invalid credentials or login error displayed.")

        if _is_logged_in(page):
            return

    raise TimeoutError("Login timed out before reaching a logged-in state.")


def _is_logged_in(page: Page) -> bool:
    """Return True when the page indicates an authenticated LinkedIn session."""
    url = page.url.lower()
    if "/login" in url or "uas/login" in url:
        return False

    logged_in_paths = ("/feed", "/mynetwork", "/jobs", "/notifications", "/messaging")
    if any(path in url for path in logged_in_paths):
        return True

    try:
        nav = page.locator('[data-test-global-nav], nav.global-nav')
        return nav.count() > 0 and nav.first.is_visible(timeout=2_000)
    except PlaywrightTimeoutError:
        return False


def _has_login_error(page: Page) -> bool:
    """Return True when LinkedIn displays a login form error."""
    error_locator = page.locator(
        '.form__input--error, #error-for-username, #error-for-password, '
        '[data-test-id="login-error"]'
    )
    try:
        return error_locator.count() > 0 and error_locator.first.is_visible(timeout=1_000)
    except PlaywrightTimeoutError:
        return False


def search_jobs(
    page: Page,
    keyword: str,
    logger: logging.Logger,
) -> None:
    """Navigate to LinkedIn Jobs and perform a search."""

    logger.info("Opening LinkedIn Jobs page...")

    page.goto(
        "https://www.linkedin.com/jobs/",
        wait_until="domcontentloaded",
    )

    page.wait_for_timeout(5000)

    #input(
     #   "Jobs page loaded. Open DevTools (F12), inspect the job search box, then press Enter..."
    #)

    logger.info("Searching for keyword: %s", keyword)

    search_box = page.locator(
        'input[placeholder*="Describe the job you want"], '
        'input[role="combobox"]'
    ).first

    search_box.wait_for(state="visible", timeout=30000)

    search_box.click()

    search_box.fill("")

    search_box.fill(keyword)

    search_box.press("Enter")

    page.wait_for_timeout(5000)

    logger.info("Job search completed.")
    logger.info("Current URL: %s", page.url)

    page.wait_for_timeout(5000)

    job_links = page.locator('a[href*="/jobs/view/"]')

    count = job_links.count()

    logger.info("Found %s job links.", count)
    jobs = []

    for i in range(min(count, 10)):
        try:
            link = job_links.nth(i)

            title = link.inner_text().strip()
            url = link.get_attribute("href")

            if title:
                jobs.append({
                    "Title": title,
                    "URL": url,
                })

                print("\n------------------")
                print(f"Job {i + 1}")
                print(f"Title: {title}")
                print(f"URL: {url}")

        except Exception as exc:
            logger.warning("Failed to read job %s: %s", i + 1, exc)

    if jobs:
        df = pd.DataFrame(jobs)

        df.to_csv(
            "output/jobs.csv",
            index=False,
        )

        logger.info("CSV saved to output/jobs.csv")
    else:
        logger.warning("No jobs found to save.")

    #input(
     #   "Capture Screenshot 09 (CSV Generated), then press Enter..."
    #)


def apply_to_job(job_url: str, resume_path: str) -> bool:
    """Submit an application for the job at the given URL."""
    raise NotImplementedError
