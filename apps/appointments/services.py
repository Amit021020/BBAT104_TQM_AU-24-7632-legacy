from django.db import transaction
from django.core.exceptions import ValidationError, PermissionDenied
from django.utils import timezone

from apps.accounts.roles import Roles
from apps.reliability.services import log_action

from .models import Appointment


@transaction.atomic
def book_appointment(form, user):

    if not user.groups.filter(name=Roles.RECEPTIONIST).exists():
        raise PermissionDenied

    appointment = form.save(commit=False)

    appointment.status = Appointment.Status.CHECKED_IN
    appointment.checked_in_at = timezone.now()
    appointment.save()

    log_action(
        user=user,
        action="CREATE",
        module="appointments",
        description="Patient assigned to doctor.",
        record_id=appointment.pk
    )

    return appointment


@transaction.atomic
def change_status(appointment_id, new_status, user):

    if not user.groups.filter(name=Roles.RECEPTIONIST).exists():
        raise PermissionDenied

    if new_status != Appointment.Status.CANCELLED:
        raise ValidationError("Invalid operation.")

    updated = Appointment.objects.filter(
        pk=appointment_id,
        status__in=[
            Appointment.Status.CHECKED_IN,
            Appointment.Status.BOOKED
        ]
    ).update(status=Appointment.Status.CANCELLED)

    if updated != 1:
        raise ValidationError(
            "Only waiting or legacy appointments can be cancelled."
        )

    log_action(
        user=user,
        action="UPDATE",
        module="appointments",
        description="Patient assignment cancelled.",
        record_id=appointment_id
    )
