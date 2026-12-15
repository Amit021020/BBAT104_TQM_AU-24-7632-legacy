from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import transaction, IntegrityError
from django.shortcuts import render, redirect

from apps.accounts.decorators import role_required
from apps.accounts.roles import Roles

from apps.reliability.services import (
    log_action,
    record_reliability_event
)

from .models import Doctor, DoctorSchedule
from .forms import DoctorScheduleForm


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


@role_required(Roles.ADMIN, Roles.RECEPTIONIST)
def schedule_list(request):

    schedules = DoctorSchedule.objects.filter(
        is_active=True
    ).select_related(
        "doctor__user",
        "doctor__department"
    )

    return render(
        request,
        "doctors/schedules.html",
        {"schedules": schedules}
    )


@role_required(Roles.RECEPTIONIST)
def schedule_create(request):

    form = DoctorScheduleForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST":

        if form.is_valid():

            try:

                with transaction.atomic():

                    schedule = form.save()

                    log_action(
                        user=request.user,
                        action="CREATE",
                        module="doctors",
                        description="Doctor schedule created.",
                        record_id=schedule.pk
                    )

            except (ValidationError, IntegrityError):

                form.add_error(
                    None,
                    "Schedule conflicts with existing data."
                )

                record_reliability_event(
                    event_type="SCHEDULE_CONFLICT",
                    module="doctors",
                    description="Conflicting schedule rejected.",
                    prevented=True
                )

            else:

                messages.success(
                    request,
                    "Doctor schedule created successfully."
                )

                return redirect("doctors:schedules")

        else:

            record_reliability_event(
                event_type="SCHEDULE_VALIDATION_FAILED",
                module="doctors",
                description="Invalid doctor schedule rejected.",
                prevented=True
            )

    return render(
        request,
        "doctors/schedule_form.html",
        {"form": form}
    )