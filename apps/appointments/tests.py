from datetime import date, time, timedelta

from django.test import TestCase
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.utils import timezone

from apps.patients.models import Patient
from apps.doctors.models import (
    Department, Doctor, DoctorSchedule
)

from .models import Appointment
from .services import change_status


class AppointmentTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="appointment_doctor"
        )

        department = Department.objects.create(
            name="General Medicine"
        )

        doctor = Doctor.objects.create(
            user=self.user,
            department=department,
            specialization="Physician",
            registration_number="DEMO-TEST",
            consultation_fee=500
        )

        self.schedule = DoctorSchedule.objects.create(
            doctor=doctor,
            date=timezone.localdate() + timedelta(days=1),
            start_time=time(9, 0),
            end_time=time(12, 0),
            slot_duration=15
        )

        self.patient = Patient.objects.create(
            full_name="Demo Patient",
            date_of_birth=date(2000, 1, 1),
            gender="M",
            phone="9999999999"
        )

    def book(self, slot=time(9, 0)):

        return Appointment.objects.create(
            patient=self.patient,
            schedule=self.schedule,
            slot_time=slot,
            reason="Routine consultation"
        )

    def test_valid_booking(self):

        appointment = self.book()

        self.assertEqual(
            appointment.status,
            Appointment.Status.BOOKED
        )

    def test_double_booking_rejected(self):

        self.book()

        with self.assertRaises(ValidationError):
            self.book()

    def test_database_constraint(self):

        self.book()

        with self.assertRaises(IntegrityError):
            with transaction.atomic():

                Appointment.objects.bulk_create([
                    Appointment(
                        patient=self.patient,
                        schedule=self.schedule,
                        slot_time=time(9, 0),
                        reason="Duplicate booking"
                    )
                ])

        self.assertEqual(Appointment.objects.count(), 1)

    def test_outside_schedule_rejected(self):

        with self.assertRaises(ValidationError):
            self.book(time(13, 0))

    def test_invalid_slot_rejected(self):

        with self.assertRaises(ValidationError):
            self.book(time(9, 7))

    def test_cancelled_slot_can_be_rebooked(self):

        appointment = self.book()

        change_status(
            appointment.pk,
            Appointment.Status.CANCELLED,
            self.user
        )

        self.book()

        self.assertEqual(Appointment.objects.count(), 2)

    def test_invalid_transition_rejected(self):

        appointment = self.book()

        with self.assertRaises(ValidationError):

            change_status(
                appointment.pk,
                Appointment.Status.COMPLETED,
                self.user
            )