from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Posting Agent Control"
admin.site.site_title = "Posting Agent Admin"
admin.site.index_title = "Operations Dashboard"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("jobs.ui_urls")),
    path("api/jobs/", include("jobs.urls")),
]
