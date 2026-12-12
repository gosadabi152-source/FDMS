from django.contrib import admin
from .models import (
    StockTransaction,
    Warehouse,
    WarehouseStock,
    StockTransfer,
    StockReceiving,
)


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = (
        'code',
        'name',
        'warehouse_type',
        'parent',
        'region',
        'woreda',
        'is_active',
    )
    search_fields = ('code', 'name', 'region', 'woreda')
    list_filter = ('warehouse_type', 'region', 'is_active')


@admin.register(WarehouseStock)
class WarehouseStockAdmin(admin.ModelAdmin):
    list_display = ('warehouse', 'fertilizer', 'quantity', 'updated_at')
    list_filter = ('warehouse', 'fertilizer')


@admin.register(StockTransfer)
class StockTransferAdmin(admin.ModelAdmin):
    list_display = (
        'reference',
        'from_warehouse',
        'to_warehouse',
        'fertilizer',
        'quantity',
        'status',
        'created_at',
    )
    search_fields = ('reference',)
    list_filter = ('status', 'fertilizer')


@admin.register(StockTransaction)
class StockTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'fertilizer',
        'transaction_type',
        'quantity',
        'created_at',
    )
    list_filter = ('transaction_type', 'fertilizer')


@admin.register(StockReceiving)
class StockReceivingAdmin(admin.ModelAdmin):
    list_display = (
        'reference',
        'warehouse',
        'fertilizer',
        'quantity',
        'received_by',
        'received_at',
    )
    search_fields = ('reference', 'warehouse__name', 'fertilizer__name')
    list_filter = ('warehouse', 'fertilizer', 'received_at')
    readonly_fields = ('received_at',)
