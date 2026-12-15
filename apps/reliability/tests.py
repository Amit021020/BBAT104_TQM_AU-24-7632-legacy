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