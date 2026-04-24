from django.utils import timezone

from agents.exceptions import JobGenerationError
from agents.job_generation_agent import JobGenerationAgent
from jobs.models import Job, JobStatus


class JobGenerationService:
    def __init__(self) -> None:
        self.agent = JobGenerationAgent()

    def generate_for_job(self, job: Job) -> Job:
        try:
            generated = self.agent.generate(request_text=job.source_request, title=job.title)
        except JobGenerationError as exc:
            job.status = JobStatus.FAILED
            job.generation_error = str(exc)
            job.save(update_fields=["status", "generation_error", "updated_at"])
            raise

        job.generated_content = generated.to_dict()
        job.generation_error = ""
        job.status = JobStatus.GENERATED
        job.generated_at = timezone.now()
        job.save(update_fields=["generated_content", "generation_error", "status", "generated_at", "updated_at"])
        return job
