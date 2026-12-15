from django import forms

from apps.patients.models import Patient
from apps.doctors.models import Doctor

from .models import Appointment


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment
        fields = ["patient", "doctor", "reason"]

        labels = {
            "reason": "Reason for visit"
        }

        widgets = {
            "reason": forms.Textarea(attrs={"rows": 3})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["patient"].queryset = (
            Patient.objects.filter(is_active=True)
            .order_by("full_name")
        )

        self.fields["doctor"].queryset = (
            Doctor.objects.filter(
                is_active=True,
                user__is_active=True,
                department__is_active=True
            )
        )

    def clean_patient(self):
        patient = self.cleaned_data["patient"]

        if Appointment.objects.filter(
            patient=patient,
            status=Appointment.Status.CHECKED_IN
        ).exists():
            raise forms.ValidationError(
                "This patient is already assigned to a doctor."
            )

        return patient
