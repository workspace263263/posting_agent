from django.urls import path

from jobs.ui_views import DashboardView, JobDetailView, JobGenerateActionView, JobPostActionView

urlpatterns = [
    path("", DashboardView.as_view(), name="dashboard"),
    path("jobs/<int:job_id>/", JobDetailView.as_view(), name="job-detail"),
    path("jobs/<int:job_id>/generate/", JobGenerateActionView.as_view(), name="job-generate-ui"),
    path("jobs/<int:job_id>/post/", JobPostActionView.as_view(), name="job-post-ui"),
]
