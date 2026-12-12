from django.db import models


class Fertilizer(models.Model):
    PRODUCT_TYPES = [
        ('UREA', 'Urea'),
        ('DAP', 'DAP'),
    ]

    name = models.CharField(max_length=100)
    fertilizer_code = models.CharField(max_length=20, unique=True)
    product_type = models.CharField(
        max_length=10,
        choices=PRODUCT_TYPES
    )
    quantity = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )
    unit = models.CharField(max_length=20, default='Qtl')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class FertilizerPrice(models.Model):
    PRODUCT_TYPES = [
        ('UREA', 'Urea'),
        ('DAP', 'DAP'),
    ]

    product_type = models.CharField(
        max_length=10,
        choices=PRODUCT_TYPES,
        unique=True
    )
    price_per_quintal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.get_product_type_display()} - {self.price_per_quintal} Birr"
