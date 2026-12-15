from django.shortcuts import render

from apps.accounts.decorators import role_required
from apps.accounts.roles import Roles

from .models import Doctor


@role_required(Roles.ADMIN, Roles.RECEPTIONIST)
def doctor_list(request):

    doctors = Doctor.objects.filter(
        is_active=True
    ).select_related(
        "user",
        "department"
    )

    return render(
        request,
        "doctors/list.html",
        {"doctors": doctors}
    )
