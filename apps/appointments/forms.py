from django import forms
from django.utils import timezone

from apps.patients.models import Patient
from apps.doctors.models import DoctorSchedule

from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            "patient",
            "schedule",
            "slot_time",
            "reason"
        ]

        widgets = {
            "slot_time": forms.TimeInput(
                attrs={"type": "time"}
            )
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["patient"].queryset = (
            Patient.objects.filter(is_active=True)
        )

        self.fields["schedule"].queryset = (
            DoctorSchedule.objects.filter(
                is_active=True,
                doctor__is_active=True,
                doctor__user__is_active=True,
                doctor__department__is_active=True,
                date__gte=timezone.localdate()
            )
        )