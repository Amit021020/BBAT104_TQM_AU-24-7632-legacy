from django.contrib import admin
from .models import Patient


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):

    list_display = (
        "uhid",
        "full_name",
        "gender",
        "phone",
        "is_active",
        "created_at"
    )

    search_fields = (
        "uhid",
        "full_name",
        "phone"
    )

    list_filter = (
        "gender",
        "is_active"
    )

    readonly_fields = (
        "uhid",
        "normalized_name",
        "created_at",
        "updated_at"
    )

    def has_delete_permission(self, request, obj=None):
        return False