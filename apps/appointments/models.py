from django.db import models
from django.core.exceptions import ValidationError

from apps.patients.models import Patient
from apps.doctors.models import Doctor, DoctorSchedule


class Appointment(models.Model):

    class Status(models.TextChoices):
        BOOKED = "BOOKED", "Legacy Booking"
        CHECKED_IN = "CHECKED_IN", "Waiting"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"

    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT
    )

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT
    )

    # Retained only to preserve historical records.
    schedule = models.ForeignKey(
        DoctorSchedule,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        editable=False
    )

    slot_time = models.TimeField(
        null=True,
        blank=True,
        editable=False
    )

    reason = models.CharField(max_length=250)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CHECKED_IN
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
        ordering = ["created_at", "pk"]

        constraints = [
            models.UniqueConstraint(
                fields=["patient"],
                condition=models.Q(status="CHECKED_IN"),
                name="prevent_duplicate_active_assignment"
            )
        ]

    def clean(self):
        super().clean()

        if not self._state.adding:
            return

        if self.patient_id and not self.patient.is_active:
            raise ValidationError("Patient is inactive.")

        if self.doctor_id and not (
            self.doctor.is_active
            and self.doctor.user.is_active
            and self.doctor.department.is_active
        ):
            raise ValidationError("Doctor is unavailable.")

        if not self.reason.strip():
            raise ValidationError("Reason for visit is required.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient.full_name} - {self.doctor}"
