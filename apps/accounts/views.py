from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from apps.patients.models import Patient
from apps.doctors.models import Doctor
from apps.reliability.models import ReliabilityEvent

from .roles import Roles


class MediCareLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


class MediCareLogoutView(LogoutView):
    next_page = "/accounts/login/"


@login_required
def dashboard(request):
    roles = set(
        request.user.groups.values_list("name", flat=True)
    )

    context = {}

    if roles.intersection({Roles.ADMIN, Roles.RECEPTIONIST}):
        context.update({
            "patient_count": Patient.objects.filter(
                is_active=True
            ).count(),
            "doctor_count": Doctor.objects.filter(
                is_active=True
            ).count(),
        })

    if Roles.ADMIN in roles:
        context["prevented_errors"] = (
            ReliabilityEvent.objects.filter(prevented=True).count()
        )

    return render(request, "dashboard.html", context)