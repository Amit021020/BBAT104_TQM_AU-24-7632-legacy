import sqlite3
from pathlib import Path
from uuid import uuid4

from django.conf import settings
from django.utils import timezone


def backup_directory():
    directory = Path(settings.BASE_DIR) / "backups"
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def verify_database(path):
    path = Path(path).resolve()

    if not path.is_file():
        raise ValueError("Database file does not exist.")

    with sqlite3.connect(
        path.as_uri() + "?mode=ro",
        uri=True
    ) as connection:

        result = connection.execute(
            "PRAGMA integrity_check"
        ).fetchall()

        if result != [("ok",)]:
            raise ValueError("Database integrity check failed.")

        violations = connection.execute(
            "PRAGMA foreign_key_check"
        ).fetchall()

        if violations:
            raise ValueError("Foreign key integrity check failed.")

    return True


def create_backup(source=None, directory=None):

    source = Path(
        source or settings.DATABASES["default"]["NAME"]
    ).resolve()

    directory = Path(
        directory or backup_directory()
    )

    directory.mkdir(parents=True, exist_ok=True)

    timestamp = timezone.localtime().strftime(
        "%Y%m%d_%H%M%S"
    )

    destination = directory / (
        f"medicare_{timestamp}_{uuid4().hex[:8]}.sqlite3"
    )

    try:
        with sqlite3.connect(
            source.as_uri() + "?mode=ro",
            uri=True
        ) as original:

            with sqlite3.connect(destination) as backup:
                original.backup(backup)

        verify_database(destination)

    except Exception:
        destination.unlink(missing_ok=True)
        raise

    return destination


def list_backups():

    return sorted(
        backup_directory().glob("medicare_*.sqlite3"),
        key=lambda path: path.stat().st_mtime,
        reverse=True
    )
