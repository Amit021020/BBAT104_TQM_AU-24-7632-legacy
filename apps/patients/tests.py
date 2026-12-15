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

from datetime import date
from django.test import TestCase
from django.core.exceptions import ValidationError
from apps.patients.models import Patient


class PotentialDuplicateTests(TestCase):

    def setUp(self):
        self.patient = Patient.objects.create(
            full_name="Anil Kumar",
            date_of_birth=date(2005, 6, 15),
            gender="M",
            phone="9876543210"
        )

    def test_same_name_phone_different_dob(self):

        with self.assertRaises(ValidationError):
            Patient.objects.create(
                full_name="Anil Kumar",
                date_of_birth=date(2005, 6, 9),
                gender="M",
                phone="9876543210"
            )

    def test_same_name_dob_different_phone(self):

        with self.assertRaises(ValidationError):
            Patient.objects.create(
                full_name="Anil Kumar",
                date_of_birth=date(2005, 6, 15),
                gender="M",
                phone="9876543211"
            )

    def test_family_members_can_share_phone(self):

        Patient.objects.create(
            full_name="Sunil Kumar",
            date_of_birth=date(2002, 1, 10),
            gender="M",
            phone="9876543210"
        )

        self.assertEqual(Patient.objects.count(), 2)

    def test_existing_patient_can_be_updated(self):

        self.patient.address = "Updated address"
        self.patient.save()

        self.patient.refresh_from_db()

        self.assertEqual(
            self.patient.address,
            "Updated address"
        )

    def test_same_name_distinct_dob_and_phone(self):

        Patient.objects.create(
            full_name="Anil Kumar",
            date_of_birth=date(2000, 1, 1),
            gender="M",
            phone="9876543212"
        )

        self.assertEqual(Patient.objects.count(), 2)
