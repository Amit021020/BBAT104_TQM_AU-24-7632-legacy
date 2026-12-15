from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError, OperationalError
from django.shortcuts import render, redirect, get_object_or_404

from apps.accounts.roles import Roles
from apps.accounts.decorators import role_required
from apps.appointments.models import Appointment
from apps.reliability.services import record_reliability_event

from .forms import ConsultationForm
from .models import Encounter
from .services import complete_consultation


@role_required(Roles.DOCTOR)
def consultation(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        schedule__doctor__user=request.user
    )

    if appointment.status != Appointment.Status.CHECKED_IN:
        messages.error(request, "Patient must be checked in.")
        return redirect("appointments:list")

    form = ConsultationForm(
        request.POST if request.method == "POST" else None
    )

    if request.method == "POST" and form.is_valid():

        try:
            complete_consultation(
                appointment.pk,
                form.cleaned_data,
                request.user
            )

        except (ValidationError, IntegrityError):
            form.add_error(
                None, "Consultation could not be completed."
            )

            record_reliability_event(
                event_type="CONSULTATION_REJECTED",
                module="encounters",
                description="Conflicting consultation prevented.",
                prevented=True
            )

        except OperationalError:
            form.add_error(
                None, "Database unavailable. Please retry."
            )

        else:
            messages.success(
                request, "Consultation completed and bill generated."
            )
            return redirect("appointments:list")

    return render(
        request,
        "encounters/form.html",
        {"form": form, "appointment": appointment}
    )


@role_required(Roles.DOCTOR)
def patient_history(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        schedule__doctor__user=request.user
    )

    encounters = Encounter.objects.filter(
        appointment__patient=appointment.patient,
        appointment__schedule__doctor__user=request.user
    ).select_related(
        "appointment", "prescription"
    ).order_by("-created_at")

    return render(
        request,
        "encounters/history.html",
        {
            "patient": appointment.patient,
            "encounters": encounters
        }
    )
