from decimal import Decimal
from django.db import transaction, IntegrityError
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from distribution.models import FertilizerOrder
from .models import Payment


@login_required(login_url='login')
def payment_list(request):
    if not hasattr(request.user, 'farmer_record'):
        messages.error(request, 'Farmer account only.')
        return redirect('home')

    farmer = request.user.farmer_record

    payments = Payment.objects.filter(
        farmer=farmer
    ).select_related('order').order_by('-created_at')

    orders = FertilizerOrder.objects.filter(
        farmer=farmer,
        status__in=['PENDING', 'CONFIRMED'],
        payment__isnull=True
    ).order_by('-created_at')

    return render(request, 'payments.html', {
        'payments': payments,
        'farmer': farmer,
        'orders': orders,
    })


@login_required(login_url='login')
@require_POST
def submit_payment(request):
    if not hasattr(request.user, 'farmer_record'):
        messages.error(request, 'Farmer account only.')
        return redirect('home')

    farmer = request.user.farmer_record

    order_id = request.POST.get('order_id')
    payment_method = request.POST.get('payment_method')
    payment_type = request.POST.get('payment_type')
    reference = request.POST.get(
        'transaction_reference', ''
    ).strip()

    allowed_methods = dict(Payment.PAYMENT_METHODS)
    allowed_types = dict(Payment.PAYMENT_TYPES)

    if payment_method not in allowed_methods:
        messages.error(request, 'Select a valid payment method.')
        return redirect('payment_list')

    if payment_type not in allowed_types:
        messages.error(request, 'Select a valid payment type.')
        return redirect('payment_list')

    if payment_type == 'MANUAL' and not reference:
        messages.error(request, 'Enter your payment reference.')
        return redirect('payment_list')

    try:
        with transaction.atomic():
            order = FertilizerOrder.objects.get(
                id=order_id,
                farmer=farmer,
                status__in=['PENDING', 'CONFIRMED']
            )

            if order.total_amount <= Decimal('0.00'):
                messages.error(
                    request,
                    'This order has an invalid total amount.'
                )
                return redirect('payment_list')

            if Payment.objects.filter(order=order).exists():
                messages.error(
                    request,
                    'This order already has a payment record.'
                )
                return redirect('payment_list')

            Payment.objects.create(
                farmer=farmer,
                order=order,
                amount=order.total_amount,
                payment_method=payment_method,
                payment_type=payment_type,
                transaction_reference=reference,
                status='PENDING',
            )

    except (FertilizerOrder.DoesNotExist, TypeError, ValueError):
        messages.error(request, 'Select a valid order.')
        return redirect('payment_list')

    except IntegrityError:
        messages.error(
            request,
            'A payment record already exists for this order.'
        )
        return redirect('payment_list')

    messages.success(
        request,
        'Payment submitted. It is waiting for admin verification.'
    )
    return redirect('payment_list')
