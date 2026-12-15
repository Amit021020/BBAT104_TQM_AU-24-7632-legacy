from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.db.models import Q
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from apps.accounts.decorators import role_required
from apps.accounts.roles import Roles
from apps.reliability.services import record_reliability_event

from .models import Patient
from .forms import PatientForm
from .services import save_patient


@role_required(Roles.ADMIN, Roles.RECEPTIONIST)
def patient_list(request):

    query = request.GET.get("q", "").strip()

    patients = Patient.objects.filter(is_active=True)

    if query:
        patients = patients.filter(
            Q(full_name__icontains=query)
            | Q(uhid__icontains=query)
            | Q(phone__icontains=query)
        )

    return render(
        request,
        "patients/list.html",
        {
            "patients": patients,
            "query": query
        }
    )


def handle_patient_form(request, patient=None):

    form = PatientForm(
        request.POST if request.method == "POST" else None,
        instance=patient
    )

    if request.method == "POST":

        if form.is_valid():

            try:

                save_patient(form, request.user)

            except (ValidationError, IntegrityError):

                form.add_error(
                    None,
                    "Registration or update conflicts "
                    "with existing patient data."
                )

                record_reliability_event(
                    event_type="PATIENT_DATA_CONFLICT",
                    module="patients",
                    description="Conflicting patient operation rejected.",
                    prevented=True
                )

            else:

                messages.success(
                    request,
                    "Patient information saved successfully."
                )

                return redirect("patients:list")

        else:

            record_reliability_event(
                event_type="PATIENT_VALIDATION_FAILED",
                module="patients",
                description="Invalid patient submission rejected.",
                prevented=True
            )

    return render(
        request,
        "patients/form.html",
        {
            "form": form,
            "patient": patient
        }
    )


@role_required(Roles.RECEPTIONIST)
def patient_create(request):

    return handle_patient_form(request)


@role_required(Roles.RECEPTIONIST)
def patient_edit(request, pk):

    patient = get_object_or_404(
        Patient,
        pk=pk,
        is_active=True
    )

    return handle_patient_form(request, patient)