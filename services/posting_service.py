from django.utils import timezone

from integrations.indeed import IndeedIntegration
from integrations.linkedin import LinkedInIntegration
from jobs.models import Job, JobPostLog, JobStatus


class JobPostingService:
    def __init__(self) -> None:
        self.integrations = {
            "linkedin": LinkedInIntegration(),
            "indeed": IndeedIntegration(),
        }

    def post_job(self, job: Job, platforms: list[str]) -> dict:
        selected_platforms = platforms or job.platform_targets or ["linkedin"]
        job.status = JobStatus.POSTING
        job.save(update_fields=["status", "updated_at"])

        results = []
        failed = False
        for platform_name in selected_platforms:
            integration = self.integrations.get(platform_name)
            if integration is None:
                results.append(
                    self._log_result(
                        job=job,
                        platform=platform_name,
                        status="failed",
                        payload={},
                        response={},
                        error_message="Unsupported platform.",
                    )
                )
                failed = True
                continue

            outcome = integration.post(job)
            success = outcome["status"] in {"success", "queued"}
            results.append(
                self._log_result(
                    job=job,
                    platform=platform_name,
                    status=outcome["status"],
                    payload=outcome.get("payload", {}),
                    response=outcome.get("response", {}),
                    error_message=outcome.get("error_message", ""),
                )
            )
            if not success:
                failed = True

        job.status = JobStatus.FAILED if failed else JobStatus.POSTED
        job.posted_at = timezone.now()
        job.save(update_fields=["status", "posted_at", "updated_at"])
        return {
            "job_id": job.id,
            "status": job.status,
            "results": results,
        }

    def _log_result(
        self,
        job: Job,
        platform: str,
        status: str,
        payload: dict,
        response: dict,
        error_message: str = "",
    ) -> dict:
        log = JobPostLog.objects.create(
            job=job,
            platform=platform,
            status=status,
            request_payload=payload,
            response_payload=response,
            error_message=error_message,
            external_reference=response.get("external_reference", ""),
        )
        return {
            "platform": platform,
            "status": status,
            "log_id": log.id,
            "error_message": error_message,
        }
