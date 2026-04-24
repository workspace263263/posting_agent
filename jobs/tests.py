from unittest.mock import patch

from rest_framework import status
from rest_framework.test import APITestCase

from agents.exceptions import JobGenerationError
from agents.schemas import JobGenerationResult
from jobs.models import Job, JobStatus


class JobWorkflowApiTests(APITestCase):
    def test_create_and_generate_job(self):
        create_response = self.client.post(
            "/api/jobs/",
            {
                "title": "AI Engineer",
                "source_request": "Build AI features for hiring workflows.",
                "platform_targets": ["linkedin", "indeed"],
            },
            format="json",
        )

        self.assertEqual(create_response.status_code, status.HTTP_201_CREATED)
        job_id = create_response.data["id"]

        with patch("services.generation_service.JobGenerationAgent.generate") as mocked_generate:
            mocked_generate.return_value = JobGenerationResult(
                job_description="Structured job description",
                linkedin_version="LinkedIn version",
                indeed_version="Indeed version",
            )
            generate_response = self.client.post(f"/api/jobs/{job_id}/generate/", {}, format="json")

        self.assertEqual(generate_response.status_code, status.HTTP_200_OK)
        job = Job.objects.get(pk=job_id)
        self.assertEqual(job.status, JobStatus.GENERATED)
        self.assertIn("linkedin_version", job.generated_content)

    def test_dashboard_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, "Launch polished job posts from one control room.")

    def test_generate_job_returns_explicit_ai_error(self):
        job = Job.objects.create(
            title="AI Engineer",
            source_request="Build AI features for hiring workflows.",
            platform_targets=["linkedin"],
        )

        with patch(
            "services.generation_service.JobGenerationAgent.generate",
            side_effect=JobGenerationError("GOOGLE_API_KEY is missing in .env."),
        ):
            response = self.client.post(f"/api/jobs/{job.id}/generate/", {}, format="json")

        self.assertEqual(response.status_code, status.HTTP_502_BAD_GATEWAY)
        self.assertEqual(response.data["detail"], "GOOGLE_API_KEY is missing in .env.")

        job.refresh_from_db()
        self.assertEqual(job.status, JobStatus.FAILED)
        self.assertEqual(job.generation_error, "GOOGLE_API_KEY is missing in .env.")
