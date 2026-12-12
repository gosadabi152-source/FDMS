from django.contrib import admin
from .models import Fertilizer, FertilizerPrice


@admin.register(Fertilizer)
class FertilizerAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'fertilizer_code',
        'product_type',
        'quantity',
        'unit',
    )
    search_fields = ('name', 'fertilizer_code')


@admin.register(FertilizerPrice)
class FertilizerPriceAdmin(admin.ModelAdmin):
    list_display = (
        'product_type',
        'price_per_quintal',
        'updated_at',
    )
    list_editable = ('price_per_quintal',)
