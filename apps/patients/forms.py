from django import forms

from .models import Patient


class PatientForm(forms.ModelForm):

    class Meta:

        model = Patient

        fields = [
            "full_name",
            "date_of_birth",
            "gender",
            "phone",
            "address"
        ]

        widgets = {
            "date_of_birth": forms.DateInput(
                format="%Y-%m-%d",
                attrs={"type": "date"}
            ),

            "address": forms.Textarea(
                attrs={"rows": 3}
            ),

            "phone": forms.TextInput(
                attrs={
                    "maxlength": 10,
                    "inputmode": "numeric"
                }
            )
        }

    def clean_full_name(self):

        name = self.cleaned_data["full_name"]

        return " ".join(name.split())

    def clean_phone(self):

        return self.cleaned_data["phone"].strip()

    def _post_clean(self):
        super()._post_clean()

        if self.errors:
            return

        from django.core.exceptions import ValidationError

        try:
            self.instance.validate_potential_duplicate()
        except ValidationError as error:
            self.add_error(None, error)
