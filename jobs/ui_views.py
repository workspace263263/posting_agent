from django.contrib import messages
from django.db.models import Count
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views import View

from agents.exceptions import JobGenerationError
from jobs.forms import JobPostingForm, JobRequestForm
from jobs.models import Job, JobStatus
from services.job_service import JobService


class DashboardView(View):
    template_name = "jobs/dashboard.html"

    def get(self, request: HttpRequest) -> HttpResponse:
        form = JobRequestForm()
        context = self._build_context(form=form)
        return render(request, self.template_name, context)

    def post(self, request: HttpRequest) -> HttpResponse:
        form = JobRequestForm(request.POST)
        if form.is_valid():
            job = JobService.create_job(**form.cleaned_data)
            messages.success(request, "Job request created. You can generate content or post it from the dashboard.")
            return redirect("job-detail", job_id=job.id)

        messages.error(request, "Please fix the highlighted fields and try again.")
        context = self._build_context(form=form)
        return render(request, self.template_name, context, status=400)

    def _build_context(self, form: JobRequestForm) -> dict:
        jobs = Job.objects.prefetch_related("post_logs").order_by("-created_at")[:8]
        status_counts = {
            item["status"]: item["count"]
            for item in Job.objects.values("status").annotate(count=Count("id"))
        }
        total_jobs = Job.objects.count()
        generated_jobs = status_counts.get(JobStatus.GENERATED, 0)
        posted_jobs = status_counts.get(JobStatus.POSTED, 0)
        failed_jobs = status_counts.get(JobStatus.FAILED, 0)

        return {
            "form": form,
            "jobs": jobs,
            "stats": [
                {"label": "Total Jobs", "value": total_jobs, "tone": "neutral"},
                {"label": "Generated", "value": generated_jobs, "tone": "accent"},
                {"label": "Posted", "value": posted_jobs, "tone": "success"},
                {"label": "Failed", "value": failed_jobs, "tone": "danger"},
            ],
        }


class JobDetailView(View):
    template_name = "jobs/job_detail.html"

    def get(self, request: HttpRequest, job_id: int) -> HttpResponse:
        job = get_object_or_404(Job.objects.prefetch_related("post_logs"), pk=job_id)
        posting_form = JobPostingForm(initial={"platforms": job.platform_targets})
        return render(
            request,
            self.template_name,
            {
                "job": job,
                "posting_form": posting_form,
            },
        )


class JobGenerateActionView(View):
    def post(self, request: HttpRequest, job_id: int) -> HttpResponse:
        try:
            JobService.generate_job(job_id)
        except JobGenerationError as exc:
            messages.error(request, f"AI generation failed: {exc}")
            return redirect("job-detail", job_id=job_id)

        messages.success(request, "AI content generated for this role.")
        return redirect("job-detail", job_id=job_id)


class JobPostActionView(View):
    def post(self, request: HttpRequest, job_id: int) -> HttpResponse:
        form = JobPostingForm(request.POST)
        job = get_object_or_404(Job, pk=job_id)

        if not form.is_valid():
            messages.error(request, "Select valid posting platforms before continuing.")
            return render(
                request,
                "jobs/job_detail.html",
                {
                    "job": job,
                    "posting_form": form,
                },
                status=400,
            )

        result = JobService.post_job(job_id=job_id, platforms=form.cleaned_data["platforms"])
        if result["status"] == JobStatus.FAILED:
            messages.warning(request, "Posting completed with some failures. Review the delivery log below.")
        else:
            messages.success(request, "Posting workflow triggered successfully.")
        return redirect("job-detail", job_id=job_id)
