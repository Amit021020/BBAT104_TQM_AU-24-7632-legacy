from datetime import date, time, timedelta
from unittest.mock import patch

from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.core.exceptions import ValidationError, PermissionDenied
from django.utils import timezone

from apps.accounts.roles import Roles
from apps.patients.models import Patient
from apps.doctors.models import Department, Doctor, DoctorSchedule
from apps.appointments.models import Appointment
from apps.prescriptions.models import Prescription
from apps.billing.models import Bill
from apps.billing.services import mark_paid

from .models import Encounter
from .services import complete_consultation


class ClinicalWorkflowTests(TestCase):

    def setUp(self):

        doctor_group, _ = Group.objects.get_or_create(
            name=Roles.DOCTOR
        )

        receptionist_group, _ = Group.objects.get_or_create(
            name=Roles.RECEPTIONIST
        )

        self.doctor_user = User.objects.create_user(
            username="clinical_doctor"
        )

        self.doctor_user.groups.add(doctor_group)

        self.receptionist = User.objects.create_user(
            username="clinical_receptionist"
        )

        self.receptionist.groups.add(receptionist_group)

        department = Department.objects.create(
            name="General Medicine"
        )

        doctor = Doctor.objects.create(
            user=self.doctor_user,
            department=department,
            specialization="Physician",
            registration_number="CLINICAL-001",
            consultation_fee=500
        )

        schedule = DoctorSchedule.objects.create(
            doctor=doctor,
            date=timezone.localdate() + timedelta(days=1),
            start_time=time(9, 0),
            end_time=time(12, 0),
            slot_duration=15
        )

        patient = Patient.objects.create(
            full_name="Synthetic Patient",
            date_of_birth=date(2000, 1, 1),
            gender="M",
            phone="9999999999"
        )

        self.appointment = Appointment.objects.create(
            patient=patient,
            schedule=schedule,
            slot_time=time(9, 0),
            reason="Routine consultation"
        )

        Appointment.objects.filter(
            pk=self.appointment.pk
        ).update(
            status=Appointment.Status.CHECKED_IN,
            checked_in_at=timezone.now()
        )

        self.data = {
            "symptoms": "Demo symptoms",
            "diagnosis": "Demo diagnosis",
            "medicines": "Synthetic prescription",
            "instructions": "Test instructions",
            "notes": "Test consultation"
        }

    def complete(self):

        return complete_consultation(
            self.appointment.pk,
            self.data,
            self.doctor_user
        )

    def test_complete_consultation(self):

        encounter = self.complete()

        self.appointment.refresh_from_db()

        self.assertEqual(
            self.appointment.status,
            Appointment.Status.COMPLETED
        )

        self.assertIsNotNone(
            self.appointment.completed_at
        )

        self.assertEqual(Encounter.objects.count(), 1)
        self.assertEqual(Prescription.objects.count(), 1)
        self.assertEqual(encounter.bill.amount, 500)

    def test_duplicate_consultation_rejected(self):

        self.complete()

        with self.assertRaises(ValidationError):
            self.complete()

        self.assertEqual(Encounter.objects.count(), 1)
        self.assertEqual(Bill.objects.count(), 1)

    def test_unauthorized_consultation_rejected(self):

        with self.assertRaises(PermissionDenied):

            complete_consultation(
                self.appointment.pk,
                self.data,
                self.receptionist
            )

        self.assertEqual(Encounter.objects.count(), 0)

    def test_other_doctor_rejected(self):

        other = User.objects.create_user(
            username="other_doctor"
        )

        other.groups.add(
            Group.objects.get(name=Roles.DOCTOR)
        )

        with self.assertRaises(PermissionDenied):

            complete_consultation(
                self.appointment.pk,
                self.data,
                other
            )

    def test_unchecked_appointment_rejected(self):

        Appointment.objects.filter(
            pk=self.appointment.pk
        ).update(
            status=Appointment.Status.BOOKED,
            checked_in_at=None
        )

        with self.assertRaises(ValidationError):
            self.complete()

    def test_consultation_rollback(self):

        with patch(
            "apps.encounters.services.log_action",
            side_effect=RuntimeError("Simulated failure")
        ):

            with self.assertRaises(RuntimeError):
                self.complete()

        self.appointment.refresh_from_db()

        self.assertEqual(
            self.appointment.status,
            Appointment.Status.CHECKED_IN
        )

        self.assertEqual(Encounter.objects.count(), 0)
        self.assertEqual(Prescription.objects.count(), 0)
        self.assertEqual(Bill.objects.count(), 0)

    def test_payment_success(self):

        bill = self.complete().bill

        mark_paid(bill.pk, self.receptionist)

        bill.refresh_from_db()

        self.assertEqual(bill.status, Bill.Status.PAID)
        self.assertIsNotNone(bill.paid_at)
        self.assertEqual(bill.paid_by, self.receptionist)

    def test_duplicate_payment_rejected(self):

        bill = self.complete().bill

        mark_paid(bill.pk, self.receptionist)

        with self.assertRaises(ValidationError):
            mark_paid(bill.pk, self.receptionist)

    def test_unauthorized_payment_rejected(self):

        bill = self.complete().bill

        with self.assertRaises(PermissionDenied):
            mark_paid(bill.pk, self.doctor_user)

    def test_payment_rollback(self):

        bill = self.complete().bill

        with patch(
            "apps.billing.services.log_action",
            side_effect=RuntimeError("Simulated failure")
        ):

            with self.assertRaises(RuntimeError):
                mark_paid(bill.pk, self.receptionist)

        bill.refresh_from_db()

        self.assertEqual(bill.status, Bill.Status.PENDING)
        self.assertIsNone(bill.paid_at)
        self.assertIsNone(bill.paid_by)
