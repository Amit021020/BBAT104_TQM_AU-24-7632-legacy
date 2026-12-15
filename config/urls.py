from django.contrib import admin
from django.urls import path, include

from apps.accounts.views import dashboard


urlpatterns = [
    path("reliability/", include("apps.reliability.urls")),
    path("billing/", include("apps.billing.urls")),
    path("encounters/", include("apps.encounters.urls")),
    path("admin/", admin.site.urls),

    path(
        "accounts/",
        include("apps.accounts.urls")
    ),

    path("", dashboard, name="dashboard"),
    path("patients/", include("apps.patients.urls")),
    path("appointments/", include("apps.appointments.urls")),
    path("doctors/", include("apps.doctors.urls")),
]

admin.site.site_header = "MediCare Administration"
admin.site.site_title = "MediCare HMS"
admin.site.index_title = "Hospital Administration"