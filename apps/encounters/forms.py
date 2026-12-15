from django import forms


class ConsultationForm(forms.Form):
    symptoms = forms.CharField(
        max_length=3000,
        widget=forms.Textarea(attrs={"rows": 3})
    )

    diagnosis = forms.CharField(
        max_length=3000,
        widget=forms.Textarea(attrs={"rows": 3})
    )

    medicines = forms.CharField(
        required=False,
        max_length=3000,
        widget=forms.Textarea(attrs={"rows": 3}),
        help_text="Medicine, dosage, frequency and duration."
    )

    instructions = forms.CharField(
        required=False,
        max_length=3000,
        widget=forms.Textarea(attrs={"rows": 2})
    )

    notes = forms.CharField(
        required=False,
        max_length=3000,
        widget=forms.Textarea(attrs={"rows": 2})
    )
