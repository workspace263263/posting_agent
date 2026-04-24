from automation.base import BasePlatformPoster
from automation.browser import browser_session


class LinkedInPlatformPoster(BasePlatformPoster):
    """Basic Playwright skeleton for future LinkedIn job posting flows."""

    login_url = "https://www.linkedin.com/login"

    def post_job(self, payload: dict) -> dict:
        username = payload.get("username", "placeholder@example.com")
        with browser_session(headless=payload.get("headless", True)) as page:
            page.goto(self.login_url)
            self._login(page, username=username, password=payload.get("password", "placeholder-password"))
            return {
                "status": "queued",
                "message": "LinkedIn posting skeleton executed. Replace selectors and workflow steps next.",
            }

    def _login(self, page, username: str, password: str) -> None:
        page.fill("#username", username)
        page.fill("#password", password)
        page.click("button[type='submit']")
