from django.db import models
from farmers.models import Farmer
from django.contrib.auth.models import User


class Payment(models.Model):
    PAYMENT_METHODS = [
        ('TELEBIRR', 'Telebirr'),
        ('CBE', 'CBE'),
        ('EBIRR', 'eBirr'),
        ('AWASH', 'Awash Bank'),
        ('ZEMEN', 'Zemen Bank'),
        ('SINQEE', 'Siinqee Bank'),
        ('OROMIA', 'Oromia Bank'),
        ('OCB', 'Oromia Cooperative Bank'),
        ('OTHER', 'Other Bank'),
    ]

    PAYMENT_TYPES = [
        ('ONLINE', 'Online Payment'),
        ('MANUAL', 'Manual Payment'),
    ]

    PAYMENT_STATUS = [
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
        ('REJECTED', 'Rejected'),
    ]

    REJECTION_REASONS = [
        ('FAKE_INVOICE', 'Fake Invoice'),
        ('WRONG_ACCOUNT', 'Wrong Account'),
        ('WRONG_AMOUNT', 'Wrong Amount'),
        ('INVALID_REFERENCE', 'Invalid Transaction Reference'),
        ('OTHER', 'Other'),
    ]

    farmer = models.ForeignKey(
        Farmer,
        on_delete=models.PROTECT,
        related_name='payments'
    )

    order = models.OneToOneField(
        'distribution.FertilizerOrder',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='payment'
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS
    )

    payment_type = models.CharField(
        max_length=10,
        choices=PAYMENT_TYPES
    )

    transaction_reference = models.CharField(
        max_length=100,
        blank=True
    )

    status = models.CharField(
        max_length=10,
        choices=PAYMENT_STATUS,
        default='PENDING'
    )

    rejection_reason = models.CharField(
        max_length=30,
        choices=REJECTION_REASONS,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    verified_at = models.DateTimeField(
        null=True,
        blank=True
    )

    verified_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='verified_payments'
    )

    verification_note = models.TextField(blank=True)

    def __str__(self):
        return f"{self.farmer.full_name} - {self.amount} Birr - {self.status}"
