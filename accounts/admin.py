from django.contrib import admin
from .models import UploadedFile

@admin.register(UploadedFile)
class UploadedFileAdmin(admin.ModelAdmin):
    list_display = ("original_name", "owner", "size", "uploaded_at")
    list_filter = ("uploaded_at",)
    search_fields = ("original_name", "owner__username")
