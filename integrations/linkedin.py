from automation.linkedin import LinkedInPlatformPoster
from integrations.base import BaseJobBoardIntegration


class LinkedInIntegration(BaseJobBoardIntegration):
    platform_name = "linkedin"

    def __init__(self) -> None:
        self.poster = LinkedInPlatformPoster()

    def build_payload(self, job) -> dict:
        return {
            "title": job.title,
            "description": job.generated_content.get("linkedin_version", ""),
            "username": "placeholder@example.com",
            "password": "placeholder-password",
            "headless": True,
        }

    def post(self, job) -> dict:
        payload = self.build_payload(job)
        try:
            response = self.poster.post_job(payload)
            return {
                "status": "success",
                "payload": payload,
                "response": response,
            }
        except Exception as exc:  # pragma: no cover - depends on Playwright runtime
            return {
                "status": "failed",
                "payload": payload,
                "response": {},
                "error_message": str(exc),
            }
