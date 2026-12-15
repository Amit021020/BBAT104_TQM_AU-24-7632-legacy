from django.db import transaction
from django.core.exceptions import ValidationError
from django.utils import timezone

from apps.reliability.services import log_action

from .models import Appointment


@transaction.atomic
def book_appointment(form, user):

    appointment = form.save()

    log_action(
        user=user,
        action="CREATE",
        module="appointments",
        description="Appointment booked.",
        record_id=appointment.pk
    )

    return appointment


@transaction.atomic
def change_status(appointment_id, new_status, user):

    allowed = {
        Appointment.Status.CHECKED_IN: {
            Appointment.Status.BOOKED
        },
        Appointment.Status.CANCELLED: {
            Appointment.Status.BOOKED
        }
    }

    if new_status not in allowed:
        raise ValidationError("Invalid appointment transition.")

    updates = {"status": new_status}

    if new_status == Appointment.Status.CHECKED_IN:
        updates["checked_in_at"] = timezone.now()

    queryset = Appointment.objects.filter(
        pk=appointment_id,
        status__in=allowed[new_status]
    )

    if new_status == Appointment.Status.CHECKED_IN:
        queryset = queryset.filter(
            schedule__date=timezone.localdate()
        )

    updated = queryset.update(**updates)

    if updated != 1:
        raise ValidationError(
            "Appointment cannot be changed from its current state."
        )

    log_action(
        user=user,
        action="UPDATE",
        module="appointments",
        description=f"Appointment status changed to {new_status}.",
        record_id=appointment_id
    )