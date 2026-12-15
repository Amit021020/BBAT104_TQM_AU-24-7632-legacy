from datetime import date
from unittest.mock import patch

from django.test import TestCase
from django.contrib.auth.models import User, Group
from django.core.exceptions import ValidationError, PermissionDenied
from django.db import IntegrityError, transaction

from apps.accounts.roles import Roles
from apps.patients.models import Patient
from apps.doctors.models import Department, Doctor

from .models import Appointment
from .forms import AppointmentForm
from .services import book_appointment, change_status


class AssignmentTests(TestCase):

    def setUp(self):

        self.receptionist = User.objects.create_user(
            username="test_receptionist"
        )

        group, _ = Group.objects.get_or_create(
            name=Roles.RECEPTIONIST
        )

        self.receptionist.groups.add(group)

        self.doctor_user = User.objects.create_user(
            username="test_doctor"
        )

        department = Department.objects.create(
            name="General Medicine"
        )

        self.doctor = Doctor.objects.create(
            user=self.doctor_user,
            department=department,
            specialization="Physician",
            registration_number="TEST-001",
            consultation_fee=500
        )

        self.patient = Patient.objects.create(
            full_name="Synthetic Patient",
            date_of_birth=date(2000, 1, 1),
            gender="M",
            phone="9999999999"
        )

    def form(self):

        return AppointmentForm(data={
            "patient": self.patient.pk,
            "doctor": self.doctor.pk,
            "reason": "Routine consultation"
        })

    def assign(self):

        form = self.form()
        self.assertTrue(form.is_valid(), form.errors)

        return book_appointment(
            form,
            self.receptionist
        )

    def test_valid_assignment(self):

        appointment = self.assign()

        self.assertEqual(
            appointment.status,
            Appointment.Status.CHECKED_IN
        )

        self.assertEqual(appointment.doctor, self.doctor)
        self.assertIsNotNone(appointment.checked_in_at)
        self.assertIsNone(appointment.schedule_id)

    def test_duplicate_assignment_rejected(self):

        self.assign()

        self.assertFalse(self.form().is_valid())
        self.assertEqual(Appointment.objects.count(), 1)

    def test_database_duplicate_constraint(self):

        self.assign()

        with self.assertRaises(IntegrityError):
            with transaction.atomic():

                Appointment.objects.bulk_create([
                    Appointment(
                        patient=self.patient,
                        doctor=self.doctor,
                        reason="Duplicate"
                    )
                ])

    def test_inactive_doctor_rejected(self):

        self.doctor.is_active = False
        self.doctor.save()

        self.assertFalse(self.form().is_valid())

    def test_inactive_patient_rejected(self):

        self.patient.is_active = False
        self.patient.save()

        self.assertFalse(self.form().is_valid())

    def test_unauthorized_assignment_rejected(self):

        form = self.form()
        self.assertTrue(form.is_valid())

        with self.assertRaises(PermissionDenied):

            book_appointment(
                form,
                self.doctor_user
            )

    def test_cancelled_patient_can_be_reassigned(self):

        appointment = self.assign()

        change_status(
            appointment.pk,
            Appointment.Status.CANCELLED,
            self.receptionist
        )

        self.assign()

        self.assertEqual(Appointment.objects.count(), 2)

    def test_invalid_transition_rejected(self):

        appointment = self.assign()

        with self.assertRaises(ValidationError):

            change_status(
                appointment.pk,
                Appointment.Status.COMPLETED,
                self.receptionist
            )

    def test_assignment_rollback(self):

        with patch(
            "apps.appointments.services.log_action",
            side_effect=RuntimeError("Simulated failure")
        ):

            with self.assertRaises(RuntimeError):
                self.assign()

        self.assertEqual(Appointment.objects.count(), 0)
