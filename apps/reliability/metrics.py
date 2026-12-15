from apps.appointments.models import Appointment
from apps.billing.models import Bill


def average_minutes(durations):

    values = [
        duration.total_seconds() / 60
        for duration in durations
        if duration.total_seconds() >= 0
    ]

    if not values:
        return None

    return round(sum(values) / len(values), 2)


def calculate_metrics():

    completed = Appointment.objects.filter(
        status=Appointment.Status.COMPLETED,
        checked_in_at__isnull=False,
        completed_at__isnull=False
    )

    paid = Bill.objects.filter(
        status=Bill.Status.PAID,
        paid_at__isnull=False
    ).select_related("encounter__appointment")

    clinical = [
        appointment.completed_at - appointment.checked_in_at
        for appointment in completed
    ]

    billing = [
        bill.paid_at - bill.created_at
        for bill in paid
    ]

    total_visit = [
        bill.paid_at - bill.encounter.appointment.checked_in_at
        for bill in paid
        if bill.encounter.appointment.checked_in_at
    ]

    return {
        "clinical_minutes": average_minutes(clinical),
        "billing_minutes": average_minutes(billing),
        "visit_minutes": average_minutes(total_visit),
        "completed_count": completed.count(),
        "paid_count": paid.count()
    }
