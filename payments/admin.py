from django import forms
from django.contrib import admin
from django.db import transaction
from django.utils import timezone

from .models import Payment


class PaymentAdminForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = '__all__'

    def clean(self):
        cleaned_data = super().clean()

        status = cleaned_data.get('status')
        note = cleaned_data.get('verification_note') or ''
        reason = cleaned_data.get('rejection_reason')
        order = cleaned_data.get('order')
        farmer = cleaned_data.get('farmer')
        amount = cleaned_data.get('amount')

        if status in ('PAID', 'REJECTED') and not note.strip():
            self.add_error(
                'verification_note',
                'Enter a verification note before changing this status.'
            )

        if status == 'REJECTED' and not reason:
            self.add_error(
                'rejection_reason',
                'Select a reason for rejecting this payment.'
            )

        if status in ('PAID', 'PENDING'):
            cleaned_data['rejection_reason'] = ''

        if order:
            if farmer != order.farmer:
                self.add_error(
                    'farmer',
                    'Payment farmer must match the order farmer.'
                )

            if amount != order.total_amount:
                self.add_error(
                    'amount',
                    'Payment amount must match the order total.'
                )

        return cleaned_data


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    form = PaymentAdminForm

    list_display = (
        'id',
        'farmer',
        'amount',
        'payment_method',
        'payment_type',
        'status',
        'rejection_reason',
        'verified_by',
        'created_at',
    )

    list_filter = (
        'payment_method',
        'payment_type',
        'status',
        'rejection_reason',
    )

    search_fields = (
        'farmer__full_name',
        'farmer__farmer_code',
        'transaction_reference',
    )

    readonly_fields = (
        'farmer',
        'order',
        'amount',
        'payment_method',
        'payment_type',
        'transaction_reference',
        'created_at',
        'verified_at',
        'verified_by',
    )

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    @transaction.atomic
    def save_model(self, request, obj, form, change):
        old_status = None

        if change and obj.pk:
            old_payment = Payment.objects.select_for_update().get(
                pk=obj.pk
            )
            old_status = old_payment.status

        if (
            obj.status in ('PAID', 'REJECTED')
            and old_status != obj.status
        ):
            obj.verified_by = request.user
            obj.verified_at = timezone.now()

        elif obj.status == 'PENDING':
            obj.verified_by = None
            obj.verified_at = None

        super().save_model(request, obj, form, change)

        if obj.order and old_status != obj.status:
            order = obj.order.__class__.objects.select_for_update().get(
                pk=obj.order_id
            )

            if obj.status == 'PAID':
                order.status = 'CONFIRMED'
                order.save(update_fields=['status'])

            elif obj.status == 'REJECTED':
                order.status = 'CANCELLED'
                order.save(update_fields=['status'])
