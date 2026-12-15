from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError, OperationalError
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from apps.accounts.decorators import role_required
from apps.accounts.roles import Roles
from apps.reliability.services import record_reliability_event

from .models import Appointment
from .forms import AppointmentForm
from .services import book_appointment, change_status


@role_required(Roles.ADMIN, Roles.RECEPTIONIST, Roles.DOCTOR)
def appointment_list(request):

    appointments = Appointment.objects.select_related(
        "patient",
        "schedule__doctor__user"
    )

    if not request.user.groups.filter(
        name__in=[Roles.ADMIN, Roles.RECEPTIONIST]
    ).exists():
        appointments = appointments.filter(
            schedule__doctor__user=request.user
        )

    return render(
        request,
        "appointments/list.html",
        {"appointments": appointments}
    )


@role_required(Roles.RECEPTIONIST)
def appointment_create(request):

    form = AppointmentForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST":

        if form.is_valid():
            try:
                book_appointment(form, request.user)

            except (IntegrityError, ValidationError):
                form.add_error(
                    None,
                    "Appointment conflicts with existing data."
                )

            except OperationalError:
                form.add_error(
                    None,
                    "Database temporarily unavailable. Please retry."
                )

                return render(
                    request,
                    "appointments/form.html",
                    {"form": form},
                    status=503
                )

            else:
                messages.success(
                    request, "Appointment booked successfully."
                )

                return redirect("appointments:list")

        record_reliability_event(
            event_type="BOOKING_REJECTED",
            module="appointments",
            description="Invalid or conflicting booking rejected.",
            prevented=True
        )

    return render(
        request,
        "appointments/form.html",
        {"form": form}
    )


@role_required(Roles.RECEPTIONIST)
@require_POST
def appointment_status(request, pk):

    try:
        change_status(
            pk,
            request.POST.get("status"),
            request.user
        )

    except ValidationError:

        record_reliability_event(
            event_type="INVALID_TRANSITION",
            module="appointments",
            description="Invalid appointment transition rejected.",
            prevented=True
        )

        messages.error(
            request, "Invalid appointment operation."
        )

    except OperationalError:
        messages.error(
            request, "Database temporarily unavailable. Please retry."
        )

    else:
        messages.success(
            request, "Appointment updated successfully."
        )

    return redirect("appointments:list")