from django.db import models


class JobStatus(models.TextChoices):
    DRAFT = "draft", "Draft"
    GENERATED = "generated", "Generated"
    POSTING = "posting", "Posting"
    POSTED = "posted", "Posted"
    FAILED = "failed", "Failed"


class Job(models.Model):
    title = models.CharField(max_length=255)
    source_request = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=JobStatus.choices,
        default=JobStatus.DRAFT,
    )
    generated_content = models.JSONField(default=dict, blank=True)
    generation_error = models.TextField(blank=True)
    platform_targets = models.JSONField(default=list, blank=True)
    generated_at = models.DateTimeField(null=True, blank=True)
    posted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.title} ({self.status})"


class JobPostLog(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="post_logs")
    platform = models.CharField(max_length=50)
    status = models.CharField(max_length=20)
    request_payload = models.JSONField(default=dict, blank=True)
    response_payload = models.JSONField(default=dict, blank=True)
    external_reference = models.CharField(max_length=255, blank=True)
    error_message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.platform} - {self.status}"
