from django.contrib import admin
from .models import Department, Doctor, DoctorSchedule


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):

    list_display = ("name", "is_active")
    search_fields = ("name",)


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):

    list_display = (
        "user",
        "department",
        "specialization",
        "consultation_fee",
        "is_active"
    )

    list_filter = ("department", "is_active")


@admin.register(DoctorSchedule)
class DoctorScheduleAdmin(admin.ModelAdmin):

    list_display = (
        "doctor",
        "date",
        "start_time",
        "end_time",
        "slot_duration",
        "is_active"
    )

    list_filter = ("date", "is_active")

# Hide legacy scheduling from administration.
# Historical database records remain preserved.
if admin.site.is_registered(DoctorSchedule):
    admin.site.unregister(DoctorSchedule)
