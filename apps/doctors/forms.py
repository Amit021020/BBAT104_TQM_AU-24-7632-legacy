from django import forms
from django.utils import timezone

from .models import Doctor, DoctorSchedule


class DoctorScheduleForm(forms.ModelForm):

    class Meta:

        model = DoctorSchedule

        fields = [
            "doctor",
            "date",
            "start_time",
            "end_time",
            "slot_duration"
        ]

        widgets = {
            "date": forms.DateInput(
                attrs={"type": "date"}
            ),

            "start_time": forms.TimeInput(
                attrs={"type": "time"}
            ),

            "end_time": forms.TimeInput(
                attrs={"type": "time"}
            )
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields["doctor"].queryset = (
            Doctor.objects.filter(
                is_active=True,
                user__is_active=True,
                department__is_active=True
            )
        )

    def clean_date(self):

        date = self.cleaned_data["date"]

        if date < timezone.localdate():

            raise forms.ValidationError(
                "Cannot create schedules for past dates."
            )

        return date