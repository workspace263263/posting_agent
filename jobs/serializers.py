from rest_framework import serializers

from jobs.models import Job, JobPostLog


class JobCreateSerializer(serializers.Serializer):
    title = serializers.CharField(max_length=255)
    source_request = serializers.CharField()
    platform_targets = serializers.ListField(
        child=serializers.CharField(max_length=50),
        required=False,
        default=list,
    )


class JobPostLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobPostLog
        fields = (
            "id",
            "platform",
            "status",
            "request_payload",
            "response_payload",
            "external_reference",
            "error_message",
            "created_at",
        )


class JobDetailSerializer(serializers.ModelSerializer):
    post_logs = JobPostLogSerializer(many=True, read_only=True)

    class Meta:
        model = Job
        fields = (
            "id",
            "title",
            "source_request",
            "status",
            "generated_content",
            "generation_error",
            "platform_targets",
            "generated_at",
            "posted_at",
            "created_at",
            "updated_at",
            "post_logs",
        )


class JobPostingSerializer(serializers.Serializer):
    platforms = serializers.ListField(
        child=serializers.CharField(max_length=50),
        required=False,
        default=list,
    )
