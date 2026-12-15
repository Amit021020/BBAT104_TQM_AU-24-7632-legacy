from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group

from apps.accounts.roles import Roles


class Command(BaseCommand):

    help = "Create MediCare application roles"

    def handle(self, *args, **options):

        for role in Roles.ALL:

            group, created = Group.objects.get_or_create(
                name=role
            )

            if created:
                self.stdout.write(
                    self.style.SUCCESS(f"Created: {role}")
                )
            else:
                self.stdout.write(f"Already exists: {role}")

        self.stdout.write(
            self.style.SUCCESS("Role setup completed.")
        )