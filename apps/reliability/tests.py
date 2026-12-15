from django.test import TestCase
from django.contrib.auth.models import User

from .models import AuditLog, ReliabilityEvent
from .services import log_action, record_reliability_event


class ReliabilityServiceTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="test_receptionist",
            password="SyntheticTestPassword123"
        )

    def test_audit_log_creation(self):

        log = log_action(
            user=self.user,
            action="CREATE",
            module="patients",
            description="Synthetic patient registered",
            record_id=1
        )

        self.assertEqual(AuditLog.objects.count(), 1)
        self.assertEqual(log.user, self.user)
        self.assertEqual(log.action, "CREATE")
        self.assertEqual(log.record_id, "1")

    def test_reliability_event_creation(self):

        event = record_reliability_event(
            event_type="DUPLICATE_PATIENT",
            module="patients",
            description="Duplicate registration blocked",
            prevented=True
        )

        self.assertEqual(
            ReliabilityEvent.objects.count(),
            1
        )

        self.assertTrue(event.prevented)

import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase, SimpleTestCase
from django.contrib.auth.models import User, Group
from django.urls import reverse

from apps.accounts.roles import Roles
from apps.reliability.recovery import (
    create_backup,
    verify_database
)
from apps.reliability.metrics import average_minutes


class BackupRecoveryTests(SimpleTestCase):

    def setUp(self):

        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)

        self.root = Path(self.directory.name)
        self.source = self.root / "source.sqlite3"

        with sqlite3.connect(self.source) as connection:

            connection.execute(
                "CREATE TABLE patients (id INTEGER PRIMARY KEY, name TEXT)"
            )

            connection.execute(
                "INSERT INTO patients VALUES (1, 'Synthetic Patient')"
            )

    def test_backup_creation(self):

        backup = create_backup(
            self.source,
            self.root / "backups"
        )

        self.assertTrue(backup.exists())
        self.assertTrue(verify_database(backup))

    def test_backup_preserves_records(self):

        backup = create_backup(
            self.source,
            self.root / "backups"
        )

        with sqlite3.connect(backup) as connection:
            records = connection.execute(
                "SELECT * FROM patients"
            ).fetchall()

        self.assertEqual(
            records,
            [(1, "Synthetic Patient")]
        )

    def test_recover_deleted_record(self):

        backup = create_backup(
            self.source,
            self.root / "backups"
        )

        with sqlite3.connect(self.source) as connection:
            connection.execute("DELETE FROM patients")

        with sqlite3.connect(backup) as original:
            with sqlite3.connect(self.source) as destination:
                original.backup(destination)

        with sqlite3.connect(self.source) as connection:
            count = connection.execute(
                "SELECT COUNT(*) FROM patients"
            ).fetchone()[0]

        self.assertEqual(count, 1)
        self.assertTrue(verify_database(self.source))

    def test_corrupted_backup_rejected(self):

        corrupted = self.root / "corrupted.sqlite3"
        corrupted.write_bytes(b"Invalid database content")

        with self.assertRaises(sqlite3.DatabaseError):
            verify_database(corrupted)

    def test_missing_backup_rejected(self):

        with self.assertRaises(ValueError):
            verify_database(self.root / "missing.sqlite3")


class ReliabilityAccessTests(TestCase):

    def setUp(self):

        self.admin = User.objects.create_user(
            username="reliability_admin"
        )

        self.receptionist = User.objects.create_user(
            username="reliability_receptionist"
        )

        admin_group, _ = Group.objects.get_or_create(
            name=Roles.ADMIN
        )

        receptionist_group, _ = Group.objects.get_or_create(
            name=Roles.RECEPTIONIST
        )

        self.admin.groups.add(admin_group)
        self.receptionist.groups.add(receptionist_group)

    def test_admin_dashboard_access(self):

        self.client.force_login(self.admin)

        response = self.client.get(
            reverse("reliability:dashboard")
        )

        self.assertEqual(response.status_code, 200)

    def test_receptionist_dashboard_denied(self):

        self.client.force_login(self.receptionist)

        response = self.client.get(
            reverse("reliability:dashboard")
        )

        self.assertEqual(response.status_code, 403)

    def test_unauthorized_backup_denied(self):

        self.client.force_login(self.receptionist)

        response = self.client.post(
            reverse("reliability:backup")
        )

        self.assertEqual(response.status_code, 403)

    def test_backup_requires_post(self):

        self.client.force_login(self.admin)

        response = self.client.get(
            reverse("reliability:backup")
        )

        self.assertEqual(response.status_code, 405)

    def test_admin_backup_action(self):

        self.client.force_login(self.admin)

        with patch(
            "apps.reliability.views.create_backup",
            return_value=Path("medicare_test.sqlite3")
        ) as backup:

            response = self.client.post(
                reverse("reliability:backup")
            )

        self.assertEqual(response.status_code, 302)
        backup.assert_called_once()


class MetricsTests(SimpleTestCase):

    def test_average_calculation(self):

        result = average_minutes([
            timedelta(minutes=10),
            timedelta(minutes=20)
        ])

        self.assertEqual(result, 15)

    def test_empty_metrics(self):

        self.assertIsNone(average_minutes([]))

    def test_negative_duration_ignored(self):

        result = average_minutes([
            timedelta(minutes=-10),
            timedelta(minutes=20)
        ])

        self.assertEqual(result, 20)
