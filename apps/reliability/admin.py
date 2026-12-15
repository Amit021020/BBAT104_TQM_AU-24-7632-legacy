from django.contrib import admin
from .models import AuditLog, ReliabilityEvent


class ReadOnlyAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AuditLog)
class AuditLogAdmin(ReadOnlyAdmin):

    list_display = (
        "user",
        "action",
        "module",
        "record_id",
        "timestamp"
    )

    list_filter = ("action", "module")

    search_fields = (
        "description",
        "record_id"
    )


@admin.register(ReliabilityEvent)
class ReliabilityEventAdmin(ReadOnlyAdmin):

    list_display = (
        "event_type",
        "module",
        "severity",
        "prevented",
        "timestamp"
    )

    list_filter = (
        "severity",
        "prevented",
        "module"
    )