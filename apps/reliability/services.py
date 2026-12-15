from .models import AuditLog, ReliabilityEvent


def log_action(
    user,
    action,
    module,
    description,
    record_id=""
):
    return AuditLog.objects.create(
        user=user if getattr(user, "is_authenticated", False) else None,
        action=action,
        module=module,
        description=description,
        record_id=str(record_id)
    )


def record_reliability_event(
    event_type,
    module,
    description,
    severity="MEDIUM",
    prevented=False
):
    return ReliabilityEvent.objects.create(
        event_type=event_type,
        module=module,
        description=description,
        severity=severity,
        prevented=prevented
    )