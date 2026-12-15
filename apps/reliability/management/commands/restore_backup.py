import sqlite3
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import connections

from apps.reliability.recovery import (
    backup_directory,
    create_backup,
    verify_database
)
from apps.reliability.services import log_action


class Command(BaseCommand):

    help = "Restore a verified database backup while the server is offline."

    def add_arguments(self, parser):
        parser.add_argument("filename")
        parser.add_argument(
            "--confirm-offline",
            action="store_true"
        )

    def handle(self, *args, **options):

        if not options["confirm_offline"]:
            raise CommandError(
                "Stop the application before restoring."
            )

        filename = options["filename"]

        if Path(filename).name != filename:
            raise CommandError("Invalid backup filename.")

        source = backup_directory() / filename

        if source.is_symlink() or not source.is_file():
            raise CommandError("Backup file not found.")

        destination = Path(
            settings.DATABASES["default"]["NAME"]
        ).resolve()

        connections.close_all()

        try:
            verify_database(source)

            safety_backup = create_backup(destination)

            with sqlite3.connect(
                source.resolve().as_uri() + "?mode=ro",
                uri=True
            ) as backup:

                with sqlite3.connect(destination) as database:
                    backup.backup(database)

            verify_database(destination)

        except (sqlite3.Error, ValueError, OSError) as error:
            raise CommandError(str(error))

        log_action(
            user=None,
            action="RESTORE",
            module="reliability",
            description=f"Database restored from {filename}.",
            record_id=filename
        )

        self.stdout.write(
            self.style.SUCCESS("Database restored successfully.")
        )

        self.stdout.write(
            f"Pre-restore safety backup: {safety_backup.name}"
        )
