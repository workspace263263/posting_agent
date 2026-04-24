from django.contrib import admin
from django.utils.html import format_html

from jobs.models import Job, JobPostLog


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "status_badge", "target_platforms", "created_at", "generated_at", "posted_at")
    search_fields = ("title", "source_request")
    list_filter = ("status",)
    readonly_fields = ("created_at", "updated_at", "generated_at", "posted_at")
    fieldsets = (
        ("Role", {"fields": ("title", "source_request", "platform_targets")}),
        ("Workflow", {"fields": ("status", "generated_content", "generation_error")}),
        ("Timestamps", {"fields": ("generated_at", "posted_at", "created_at", "updated_at")}),
    )

    def status_badge(self, obj):
        tones = {
            "draft": "#6b7280",
            "generated": "#0f766e",
            "posting": "#b45309",
            "posted": "#166534",
            "failed": "#b91c1c",
        }
        color = tones.get(obj.status, "#1f2937")
        return format_html(
            '<span style="display:inline-block;padding:0.25rem 0.65rem;border-radius:999px;'
            'background:{}18;color:{};font-weight:700;text-transform:capitalize;">{}</span>',
            color,
            color,
            obj.status,
        )

    status_badge.short_description = "Status"

    def target_platforms(self, obj):
        return ", ".join(obj.platform_targets) or "No targets"

    class Media:
        css = {"all": ("admin/custom_admin.css",)}


@admin.register(JobPostLog)
class JobPostLogAdmin(admin.ModelAdmin):
    list_display = ("id", "job", "platform", "status", "created_at")
    search_fields = ("platform", "external_reference")
    list_filter = ("platform", "status")
    readonly_fields = ("created_at",)

    class Media:
        css = {"all": ("admin/custom_admin.css",)}
