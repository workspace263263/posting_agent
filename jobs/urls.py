from django.urls import path

from jobs.views import JobGenerateView, JobListCreateView, JobPostingView

urlpatterns = [
    path("", JobListCreateView.as_view(), name="job-list-create"),
    path("<int:job_id>/generate/", JobGenerateView.as_view(), name="job-generate"),
    path("<int:job_id>/post/", JobPostingView.as_view(), name="job-post"),
]
