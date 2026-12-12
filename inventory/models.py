from django.db import models, transaction
from fertilizers.models import Fertilizer
from django.db.models import F
from django.core.exceptions import ValidationError


class StockTransaction(models.Model):
    TRANSACTION_TYPES = [
        ('IN', 'Stock In'),
        ('OUT', 'Stock Out'),
    ]

    fertilizer = models.ForeignKey(
        Fertilizer,
        on_delete=models.PROTECT,
        related_name='stock_transactions'
    )

    transaction_type = models.CharField(
        max_length=3,
        choices=TRANSACTION_TYPES
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    description = models.CharField(
        max_length=255,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.fertilizer.name} - {self.transaction_type} - {self.quantity}"


class Warehouse(models.Model):
    WAREHOUSE_TYPES = [
        ('CENTRAL', 'Central Warehouse'),
        ('REGIONAL', 'Regional Warehouse'),
        ('WOREDA', 'Woreda Warehouse'),
    ]

    code = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=150)
    warehouse_type = models.CharField(
        max_length=20,
        choices=WAREHOUSE_TYPES
    )
    parent = models.ForeignKey(
        'self',
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='child_warehouses'
    )
    region = models.CharField(max_length=100, blank=True)
    woreda = models.CharField(max_length=100, blank=True)
    address = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.code} - {self.name}'


class WarehouseStock(models.Model):
    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
        related_name='stocks'
    )
    fertilizer = models.ForeignKey(
        'fertilizers.Fertilizer',
        on_delete=models.PROTECT,
        related_name='warehouse_stocks'
    )
    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['warehouse', 'fertilizer'],
                name='unique_fertilizer_per_warehouse'
            )
        ]

    def __str__(self):
        return f'{self.warehouse.name} - {self.fertilizer.name}: {self.quantity} Qtl'


class StockTransfer(models.Model):
    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]

    from_warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
        related_name='outgoing_transfers'
    )
    to_warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
        related_name='incoming_transfers'
    )
    fertilizer = models.ForeignKey(
        'fertilizers.Fertilizer',
        on_delete=models.PROTECT
    )
    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )
    reference = models.CharField(max_length=100, unique=True)
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.reference} - {self.quantity} Qtl'


class StockReceiving(models.Model):
    reference = models.CharField(max_length=100, unique=True)

    warehouse = models.ForeignKey(
        Warehouse,
        on_delete=models.PROTECT,
        related_name='stock_receivings'
    )

    fertilizer = models.ForeignKey(
        'fertilizers.Fertilizer',
        on_delete=models.PROTECT,
        related_name='stock_receivings'
    )

    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    received_by = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='stock_receivings'
    )

    received_at = models.DateTimeField(auto_now_add=True)
    note = models.TextField(blank=True)

    def save(self, *args, **kwargs):
        with transaction.atomic():
            if self.pk and StockReceiving.objects.filter(pk=self.pk).exists():
                raise ValidationError(
                    'Receiving records cannot be edited. Create a new record instead.'
                )

            if self.quantity <= 0:
                raise ValidationError('Received quantity must be greater than zero.')

            if not self.warehouse.is_active:
                raise ValidationError('Cannot receive stock into an inactive warehouse.')

            super().save(*args, **kwargs)

            stock, created = WarehouseStock.objects.get_or_create(
                warehouse=self.warehouse,
                fertilizer=self.fertilizer,
                defaults={'quantity': self.quantity}
            )

            if not created:
                WarehouseStock.objects.filter(pk=stock.pk).update(
                    quantity=F('quantity') + self.quantity
                )

    def delete(self, *args, **kwargs):
        raise ValidationError(
            'Receiving records cannot be deleted because they affect stock history.'
        )

    def __str__(self):
        return f'{self.reference} - {self.quantity} Qtl'
