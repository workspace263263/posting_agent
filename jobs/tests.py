from rest_framework import status
from rest_framework.test import APITestCase

from jobs.models import Job


class DashboardTests(APITestCase):
    def test_dashboard_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, "Launch polished job posts from one control room.")

    def test_dashboard_lists_jobs(self):
        Job.objects.create(
            title="AI Engineer",
            source_request="Build AI features for hiring workflows.",
            platform_targets=["linkedin"],
        )

        response = self.client.get("/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, "AI Engineer")
