from django.db import transaction
from django.core.exceptions import ValidationError, PermissionDenied
from django.utils import timezone

from apps.accounts.roles import Roles
from apps.reliability.services import log_action

from .models import Bill


@transaction.atomic
def mark_paid(bill_id, user):

    if not user.groups.filter(name=Roles.RECEPTIONIST).exists():
        raise PermissionDenied

    updated = Bill.objects.filter(
        pk=bill_id,
        status=Bill.Status.PENDING
    ).update(
        status=Bill.Status.PAID,
        paid_at=timezone.now(),
        paid_by=user
    )

    if updated != 1:
        raise ValidationError(
            "Bill does not exist or has already been paid."
        )

    log_action(
        user=user,
        action="UPDATE",
        module="billing",
        description="Payment recorded successfully.",
        record_id=bill_id
    )
