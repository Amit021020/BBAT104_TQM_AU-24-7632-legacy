from django.db import transaction
from django.core.exceptions import ValidationError, PermissionDenied
from django.utils import timezone

from apps.accounts.roles import Roles
from apps.appointments.models import Appointment
from apps.prescriptions.models import Prescription
from apps.billing.models import Bill
from apps.reliability.services import log_action

from .models import Encounter


@transaction.atomic
def complete_consultation(appointment_id, data, user):

    if not user.groups.filter(name=Roles.DOCTOR).exists():
        raise PermissionDenied

    appointment = Appointment.objects.select_related(
        "schedule__doctor"
    ).get(pk=appointment_id)

    if appointment.schedule.doctor.user_id != user.pk:
        raise PermissionDenied

    if not data["symptoms"].strip() or not data["diagnosis"].strip():
        raise ValidationError("Symptoms and diagnosis are required.")

    updated = Appointment.objects.filter(
        pk=appointment_id,
        status=Appointment.Status.CHECKED_IN
    ).update(
        status=Appointment.Status.COMPLETED,
        completed_at=timezone.now()
    )

    if updated != 1:
        raise ValidationError(
            "Only checked-in appointments can be completed."
        )

    encounter = Encounter.objects.create(
        appointment=appointment,
        symptoms=data["symptoms"],
        diagnosis=data["diagnosis"],
        notes=data.get("notes", "")
    )

    if data.get("medicines") or data.get("instructions"):
        Prescription.objects.create(
            encounter=encounter,
            medicines=data.get("medicines", ""),
            instructions=data.get("instructions", "")
        )

    Bill.objects.create(
        encounter=encounter,
        amount=appointment.schedule.doctor.consultation_fee
    )

    log_action(
        user=user,
        action="CREATE",
        module="encounters",
        description="Consultation completed and bill generated.",
        record_id=encounter.pk
    )

    return encounter
