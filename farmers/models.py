from django.db import models
from django.contrib.auth.models import User


class Farmer(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='farmer_record'
    )

    farmer_code = models.CharField(
        max_length=20,
        unique=True
    )

    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    region = models.CharField(max_length=100)
    woreda = models.CharField(max_length=100)
    kebele = models.CharField(max_length=100)

    farm_area = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name
