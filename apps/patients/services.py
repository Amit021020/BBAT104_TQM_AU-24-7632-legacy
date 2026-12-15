from django.db import transaction

from apps.reliability.services import log_action


@transaction.atomic
def save_patient(form, user):

    is_new = form.instance.pk is None

    patient = form.save()

    log_action(
        user=user,
        action="CREATE" if is_new else "UPDATE",
        module="patients",
        description=(
            "Patient registered."
            if is_new
            else "Patient information updated."
        ),
        record_id=patient.uhid
    )

    return patient