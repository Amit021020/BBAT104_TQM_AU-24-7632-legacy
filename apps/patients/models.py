import uuid

from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.utils import timezone


def generate_uhid():
    return f"MC-{uuid.uuid4().hex.upper()}"


class Patient(models.Model):

    class Gender(models.TextChoices):
        MALE = "M", "Male"
        FEMALE = "F", "Female"
        OTHER = "O", "Other"

    uhid = models.CharField(
        max_length=35,
        unique=True,
        default=generate_uhid,
        editable=False
    )

    full_name = models.CharField(max_length=150)

    normalized_name = models.CharField(
        max_length=150,
        editable=False
    )

    date_of_birth = models.DateField()

    gender = models.CharField(
        max_length=1,
        choices=Gender.choices
    )

    phone = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r"^[0-9]{10}$",
                message="Enter a valid 10-digit phone number."
            )
        ]
    )

    address = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "normalized_name",
                    "date_of_birth",
                    "phone"
                ],
                name="prevent_duplicate_patient"
            )
        ]

    def clean(self):
        super().clean()

        self.full_name = " ".join(self.full_name.split())
        self.normalized_name = self.full_name.casefold()

        if not self.full_name:
            raise ValidationError({
                "full_name": "Patient name is required."
            })

        if (
            self.date_of_birth
            and self.date_of_birth > timezone.localdate()
        ):
            raise ValidationError({
                "date_of_birth": "Date of birth cannot be in the future."
            })


    def validate_potential_duplicate(self):
        from django.db.models import Q
        from django.core.exceptions import ValidationError

        if not self.normalized_name:
            return

        matches = Patient.objects.filter(
            normalized_name=self.normalized_name
        ).filter(
            Q(phone=self.phone) |
            Q(date_of_birth=self.date_of_birth)
        ).exclude(pk=self.pk)

        if matches.exists():
            raise ValidationError(
                "Potential duplicate patient detected. "
                "Search and verify the existing patient record "
                "before registering again."
            )

    def save(self, *args, **kwargs):
        self.full_clean()
        self.validate_potential_duplicate()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.uhid} - {self.full_name}"