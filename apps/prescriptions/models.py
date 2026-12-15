from django.db import models
from apps.encounters.models import Encounter


class Prescription(models.Model):
    encounter = models.OneToOneField(
        Encounter,
        on_delete=models.PROTECT,
        related_name="prescription"
    )

    medicines = models.TextField()
    instructions = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prescription #{self.pk}"
