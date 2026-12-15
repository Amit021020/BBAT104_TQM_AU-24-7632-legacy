from django.contrib import admin

from .models import Department, Doctor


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
