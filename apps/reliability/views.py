import sqlite3

from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from apps.accounts.roles import Roles
from apps.accounts.decorators import role_required

from .models import AuditLog, ReliabilityEvent
from .services import log_action, record_reliability_event
from .recovery import create_backup, list_backups
from .metrics import calculate_metrics


@role_required(Roles.ADMIN)
def dashboard(request):

    context = calculate_metrics()

    context.update({
        "prevented_count": ReliabilityEvent.objects.filter(
            prevented=True
        ).count(),

        "audit_count": AuditLog.objects.count(),

        "events": ReliabilityEvent.objects.order_by(
            "-timestamp"
        )[:20],

        "audit_logs": AuditLog.objects.select_related(
            "user"
        ).order_by("-timestamp")[:30],

        "backups": [
            {
                "name": path.name,
                "size": round(path.stat().st_size / 1024, 2)
            }
            for path in list_backups()
        ]
    })

    return render(
        request,
        "reliability/dashboard.html",
        context
    )


@role_required(Roles.ADMIN)
@require_POST
def backup_database(request):

    try:
        backup = create_backup()

    except (sqlite3.Error, OSError, ValueError):

        record_reliability_event(
            event_type="BACKUP_FAILED",
            module="reliability",
            description="Database backup failed.",
            severity="HIGH",
            prevented=False
        )

        messages.error(request, "Database backup failed.")

    else:

        log_action(
            user=request.user,
            action="BACKUP",
            module="reliability",
            description="Verified database backup created.",
            record_id=backup.name
        )

        messages.success(
            request,
            f"Backup created successfully: {backup.name}"
        )

    return redirect("reliability:dashboard")
