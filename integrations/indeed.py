from integrations.base import BaseJobBoardIntegration


class IndeedIntegration(BaseJobBoardIntegration):
    platform_name = "indeed"

    def build_payload(self, job) -> dict:
        return {
            "title": job.title,
            "description": job.generated_content.get("indeed_version", ""),
        }

    def post(self, job) -> dict:
        payload = self.build_payload(job)
        return {
            "status": "queued",
            "payload": payload,
            "response": {
                "message": "Indeed integration skeleton ready for implementation.",
            },
        }
