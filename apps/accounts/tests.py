from django.test import TestCase, RequestFactory
from django.contrib.auth.models import User, Group
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.urls import reverse

from apps.accounts.decorators import role_required
from apps.accounts.roles import Roles
from apps.reliability.models import AuditLog


class AuthenticationTests(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username="demo_staff",
            password="TestPassword123!"
        )

    def test_anonymous_dashboard_access(self):

        response = self.client.get(
            reverse("dashboard")
        )

        self.assertRedirects(
            response,
            "/accounts/login/?next=/"
        )

    def test_valid_login(self):

        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "demo_staff",
                "password": "TestPassword123!"
            }
        )

        self.assertRedirects(
            response,
            reverse("dashboard")
        )

        self.assertTrue(
            AuditLog.objects.filter(
                user=self.user,
                action="LOGIN"
            ).exists()
        )

    def test_invalid_login(self):

        response = self.client.post(
            reverse("accounts:login"),
            {
                "username": "demo_staff",
                "password": "incorrect"
            }
        )

        self.assertEqual(response.status_code, 200)

        self.assertNotIn(
            "_auth_user_id",
            self.client.session
        )

        self.assertTrue(
            AuditLog.objects.filter(
                action="DENIED",
                module="accounts"
            ).exists()
        )

    def test_logout(self):

        self.client.force_login(self.user)

        response = self.client.post(
            reverse("accounts:logout")
        )

        self.assertRedirects(
            response,
            reverse("accounts:login")
        )

        self.assertNotIn(
            "_auth_user_id",
            self.client.session
        )

        self.assertTrue(
            AuditLog.objects.filter(
                user=self.user,
                action="LOGOUT"
            ).exists()
        )

    def test_unauthorized_role_rejected(self):

        request = RequestFactory().get("/")
        request.user = self.user

        @role_required(Roles.DOCTOR)
        def protected_view(request):
            return HttpResponse("Authorized")

        with self.assertRaises(PermissionDenied):
            protected_view(request)

    def test_authorized_role_accepted(self):

        group = Group.objects.create(
            name=Roles.DOCTOR
        )

        self.user.groups.add(group)

        request = RequestFactory().get("/")
        request.user = self.user

        @role_required(Roles.DOCTOR)
        def protected_view(request):
            return HttpResponse("Authorized")

        response = protected_view(request)

        self.assertEqual(response.status_code, 200)

    def test_unassigned_user_cannot_view_patient_count(self):

        self.client.force_login(self.user)

        response = self.client.get(
            reverse("dashboard")
        )

        self.assertNotContains(
            response,
            "Active Patients"
        )