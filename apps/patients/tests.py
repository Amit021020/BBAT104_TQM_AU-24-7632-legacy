from datetime import date, timedelta

from django.test import TestCase
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Patient


class PatientReliabilityTests(TestCase):

    def setUp(self):
        self.patient_data = {
            "full_name": "Demo Patient",
            "date_of_birth": date(2000, 1, 1),
            "gender": "M",
            "phone": "9999999999",
            "address": "Synthetic Address"
        }

    def test_valid_patient_registration(self):

        patient = Patient.objects.create(
            **self.patient_data
        )

        self.assertTrue(patient.uhid.startswith("MC-"))
        self.assertEqual(Patient.objects.count(), 1)

    def test_duplicate_patient_rejected(self):

        Patient.objects.create(**self.patient_data)

        with self.assertRaises(ValidationError):
            Patient.objects.create(**self.patient_data)

    def test_duplicate_normalized_name_rejected(self):

        Patient.objects.create(**self.patient_data)

        self.patient_data["full_name"] = "  DEMO   PATIENT "

        with self.assertRaises(ValidationError):
            Patient.objects.create(**self.patient_data)

    def test_invalid_phone_rejected(self):

        self.patient_data["phone"] = "123"

        with self.assertRaises(ValidationError):
            Patient.objects.create(**self.patient_data)

    def test_future_birth_date_rejected(self):

        self.patient_data["date_of_birth"] = (
            timezone.localdate() + timedelta(days=1)
        )

        with self.assertRaises(ValidationError):
            Patient.objects.create(**self.patient_data)

    def test_empty_name_rejected(self):

        self.patient_data["full_name"] = "   "

        with self.assertRaises(ValidationError):
            Patient.objects.create(**self.patient_data)

    def test_unique_uhid(self):

        first = Patient.objects.create(
            **self.patient_data
        )

        self.patient_data["full_name"] = "Second Patient"

        second = Patient.objects.create(
            **self.patient_data
        )

        self.assertNotEqual(first.uhid, second.uhid)