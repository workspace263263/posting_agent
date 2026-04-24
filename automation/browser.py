from contextlib import contextmanager

try:
    from playwright.sync_api import sync_playwright
except ImportError:  # pragma: no cover - optional dependency
    sync_playwright = None


@contextmanager
def browser_session(headless: bool = True):
    if sync_playwright is None:
        raise RuntimeError("Playwright is not installed. Add it to enable browser automation.")

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless)
        context = browser.new_context()
        page = context.new_page()
        try:
            yield page
        finally:
            context.close()
            browser.close()
