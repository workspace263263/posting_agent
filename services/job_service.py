from django.shortcuts import get_object_or_404

from jobs.models import Job
from services.generation_service import JobGenerationService
from services.posting_service import JobPostingService


class JobService:
    generation_service = JobGenerationService()
    posting_service = JobPostingService()

    @classmethod
    def list_jobs(cls):
        return Job.objects.prefetch_related("post_logs").order_by("-created_at")

    @classmethod
    def create_job(cls, title: str, source_request: str, platform_targets: list[str]) -> Job:
        return Job.objects.create(
            title=title,
            source_request=source_request,
            platform_targets=platform_targets,
        )

    @classmethod
    def generate_job(cls, job_id: int) -> Job:
        job = get_object_or_404(Job, pk=job_id)
        return cls.generation_service.generate_for_job(job)

    @classmethod
    def post_job(cls, job_id: int, platforms: list[str]) -> dict:
        job = get_object_or_404(Job.objects.prefetch_related("post_logs"), pk=job_id)
        return cls.posting_service.post_job(job=job, platforms=platforms)
