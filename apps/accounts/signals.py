from django.contrib.auth.signals import (
    user_logged_in,
    user_logged_out,
    user_login_failed
)

from django.dispatch import receiver

from apps.reliability.services import log_action


@receiver(user_logged_in)
def audit_login(sender, request, user, **kwargs):

    log_action(
        user=user,
        action="LOGIN",
        module="accounts",
        description="User successfully authenticated."
    )


@receiver(user_logged_out)
def audit_logout(sender, request, user, **kwargs):

    log_action(
        user=user,
        action="LOGOUT",
        module="accounts",
        description="User logged out."
    )


@receiver(user_login_failed)
def audit_failed_login(sender, credentials, request, **kwargs):

    log_action(
        user=None,
        action="DENIED",
        module="accounts",
        description="Invalid authentication attempt."
    )