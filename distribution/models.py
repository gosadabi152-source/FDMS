from django.db import models
from farmers.models import Farmer
from fertilizers.models import Fertilizer


class Distribution(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('DISTRIBUTED', 'Distributed'),
    ]

    farmer = models.ForeignKey(
        Farmer,
        on_delete=models.CASCADE,
        related_name='distributions'
    )

    fertilizer = models.ForeignKey(
        Fertilizer,
        on_delete=models.CASCADE,
        related_name='distributions'
    )

    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    distribution_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.farmer.full_name} - {self.fertilizer.name}"


import uuid
from decimal import Decimal


class FertilizerOrder(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    ]

    order_number = models.CharField(
        max_length=30,
        unique=True,
        blank=True
    )

    farmer = models.ForeignKey(
        Farmer,
        on_delete=models.PROTECT,
        related_name='fertilizer_orders'
    )

    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal('0.00')
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"ORD-{uuid.uuid4().hex[:12].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.order_number


class FertilizerOrderItem(models.Model):
    PRODUCT_TYPES = [
        ('UREA', 'Urea'),
        ('DAP', 'DAP'),
    ]

    order = models.ForeignKey(
        FertilizerOrder,
        on_delete=models.PROTECT,
        related_name='items'
    )

    product_type = models.CharField(
        max_length=10,
        choices=PRODUCT_TYPES
    )

    quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    unit = models.CharField(
        max_length=10,
        default='Qtl'
    )

    def __str__(self):
        return f"{self.get_product_type_display()} - {self.quantity} Qtl"
