from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator

from apps.encounters.models import Encounter


class Bill(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"

    encounter = models.OneToOneField(
        Encounter,
        on_delete=models.PROTECT,
        related_name="bill"
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    paid_at = models.DateTimeField(null=True, blank=True)

    paid_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["-created_at"]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(amount__gte=0),
                name="bill_amount_non_negative"
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(
                        status="PENDING",
                        paid_at__isnull=True,
                        paid_by__isnull=True
                    )
                    |
                    models.Q(
                        status="PAID",
                        paid_at__isnull=False,
                        paid_by__isnull=False
                    )
                ),
                name="valid_bill_payment_state"
            )
        ]

    def __str__(self):
        return f"Bill #{self.pk}"
