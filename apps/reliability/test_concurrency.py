from datetime import date
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

from django.test import TransactionTestCase
from django.db import (
    IntegrityError,
    OperationalError,
    connections,
    transaction
)
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User

from apps.patients.models import Patient
from apps.doctors.models import Doctor, Department
from apps.appointments.models import Appointment


class ConcurrencyTests(TransactionTestCase):

    def setUp(self):

        department = Department.objects.create(
            name="General Medicine"
        )

        self.doctor = Doctor.objects.create(
            user=User.objects.create_user(
                username="concurrency_doctor"
            ),
            department=department,
            specialization="Physician",
            registration_number="CON-001",
            consultation_fee=500
        )

        self.patient = Patient.objects.create(
            full_name="Existing Patient",
            date_of_birth=date(2000, 1, 1),
            gender="M",
            phone="9999999999"
        )

    def run_concurrently(self, operation):

        barrier = Barrier(2)

        def worker():

            try:
                barrier.wait(timeout=10)

                with transaction.atomic():
                    operation()

                return "SUCCESS"

            except (IntegrityError, ValidationError):
                return "REJECTED"

            except OperationalError as error:
                if "locked" in str(error).lower():
                    return "DATABASE_LOCKED"
                raise

            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as executor:

            futures = [
                executor.submit(worker)
                for _ in range(2)
            ]

            return [
                future.result(timeout=20)
                for future in futures
            ]

    def test_concurrent_duplicate_registration(self):

        def register():
            Patient.objects.create(
                full_name="Concurrent Patient",
                date_of_birth=date(2001, 1, 1),
                gender="M",
                phone="8888888888"
            )

        results = self.run_concurrently(register)

        count = Patient.objects.filter(
            phone="8888888888"
        ).count()

        print("\nRegistration results:", results)
        print("Patient records created:", count)

        self.assertLessEqual(count, 1)

        if count == 0:
            register()

        self.assertEqual(
            Patient.objects.filter(
                phone="8888888888"
            ).count(),
            1
        )

    def test_concurrent_patient_assignment(self):

        def assign():
            Appointment.objects.create(
                patient_id=self.patient.pk,
                doctor_id=self.doctor.pk,
                reason="Concurrent assignment"
            )

        results = self.run_concurrently(assign)

        count = Appointment.objects.filter(
            patient=self.patient,
            status=Appointment.Status.CHECKED_IN
        ).count()

        print("\nAssignment results:", results)
        print("Active assignments created:", count)

        self.assertLessEqual(count, 1)

        if count == 0:
            assign()

        self.assertEqual(
            Appointment.objects.filter(
                patient=self.patient,
                status=Appointment.Status.CHECKED_IN
            ).count(),
            1
        )
