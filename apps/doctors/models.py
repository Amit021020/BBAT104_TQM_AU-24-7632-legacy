from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator


class Department(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Doctor(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="doctor_profile"
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="doctors"
    )

    specialization = models.CharField(max_length=100)

    registration_number = models.CharField(
        max_length=50,
        unique=True
    )

    consultation_fee = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(consultation_fee__gte=0),
                name="doctor_fee_non_negative"
            )
        ]

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class DoctorSchedule(models.Model):

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name="schedules"
    )

    date = models.DateField()

    start_time = models.TimeField()
    end_time = models.TimeField()

    slot_duration = models.PositiveIntegerField(
        default=15,
        validators=[
            MinValueValidator(5),
            MaxValueValidator(120)
        ]
    )

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["date", "start_time"]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    end_time__gt=models.F("start_time")
                ),
                name="valid_doctor_schedule_time"
            ),
            models.UniqueConstraint(
                fields=["doctor", "date", "start_time"],
                name="unique_doctor_schedule_start"
            ),
            models.CheckConstraint(
                condition=models.Q(
                    slot_duration__gte=5,
                    slot_duration__lte=120
                ),
                name="valid_slot_duration"
            )
        ]

    def clean(self):
        super().clean()

        if not self.start_time or not self.end_time:
            return

        if self.start_time >= self.end_time:
            raise ValidationError(
                "End time must be after start time."
            )

        if self.doctor_id and self.date and self.is_active:

            overlapping = DoctorSchedule.objects.filter(
                doctor_id=self.doctor_id,
                date=self.date,
                is_active=True,
                start_time__lt=self.end_time,
                end_time__gt=self.start_time
            ).exclude(pk=self.pk)

            if overlapping.exists():
                raise ValidationError(
                    "This schedule overlaps an existing schedule."
                )

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return (
            f"{self.doctor} | {self.date} | "
            f"{self.start_time} - {self.end_time}"
        )