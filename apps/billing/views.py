from django.contrib import messages
from django.core.exceptions import ValidationError
from django.db import OperationalError
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from apps.accounts.roles import Roles
from apps.accounts.decorators import role_required
from apps.reliability.services import record_reliability_event

from .models import Bill
from .services import mark_paid


@role_required(Roles.ADMIN, Roles.RECEPTIONIST)
def bill_list(request):

    bills = Bill.objects.select_related(
        "encounter__appointment__patient",
        "encounter__appointment__schedule__doctor__user"
    )

    return render(
        request,
        "billing/list.html",
        {"bills": bills}
    )


@role_required(Roles.RECEPTIONIST)
@require_POST
def pay_bill(request, pk):

    bill = get_object_or_404(Bill, pk=pk)

    try:
        mark_paid(bill.pk, request.user)

    except ValidationError:

        record_reliability_event(
            event_type="DUPLICATE_PAYMENT",
            module="billing",
            description="Repeated payment prevented.",
            prevented=True
        )

        messages.error(request, "Bill has already been paid.")

    except OperationalError:
        messages.error(
            request, "Database unavailable. Please retry."
        )

    else:
        messages.success(request, "Payment recorded successfully.")

    return redirect("billing:list")
