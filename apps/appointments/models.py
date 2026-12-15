from datetime import datetime, timedelta

from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone

from apps.patients.models import Patient
from apps.doctors.models import DoctorSchedule


class Appointment(models.Model):

    class Status(models.TextChoices):
        BOOKED = "BOOKED", "Booked"
        CHECKED_IN = "CHECKED_IN", "Checked In"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"

    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT
    )

    schedule = models.ForeignKey(
        DoctorSchedule,
        on_delete=models.PROTECT
    )

    slot_time = models.TimeField()

    reason = models.CharField(max_length=250)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.BOOKED
    )

    created_at = models.DateTimeField(auto_now_add=True)

    checked_in_at = models.DateTimeField(
        null=True,
        blank=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["schedule__date", "slot_time"]

        constraints = [
            models.UniqueConstraint(
                fields=["schedule", "slot_time"],
                condition=~models.Q(status="CANCELLED"),
                name="prevent_double_booking"
            )
        ]

    def clean(self):
        super().clean()

        if not self.schedule_id or not self.slot_time:
            return

        if not self._state.adding:
            return

        schedule = self.schedule

        if not schedule.is_active:
            raise ValidationError("Schedule is unavailable.")

        if not (
            schedule.doctor.is_active
            and schedule.doctor.user.is_active
            and schedule.doctor.department.is_active
        ):
            raise ValidationError("Doctor is unavailable.")

        if self.patient_id and not self.patient.is_active:
            raise ValidationError("Patient is inactive.")

        if schedule.slot_duration <= 0:
            raise ValidationError("Invalid slot duration.")

        start = datetime.combine(
            schedule.date, schedule.start_time
        )

        end = datetime.combine(
            schedule.date, schedule.end_time
        )

        slot = datetime.combine(
            schedule.date, self.slot_time
        )

        duration = timedelta(minutes=schedule.slot_duration)

        if timezone.make_aware(slot) <= timezone.now():
            raise ValidationError(
                "Cannot book an appointment in the past."
            )

        if slot < start or slot + duration > end:
            raise ValidationError(
                "Appointment is outside the doctor's schedule."
            )

        if (slot - start) % duration != timedelta(0):
            raise ValidationError(
                "Select a valid appointment slot."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient.full_name} - {self.schedule.date}"
