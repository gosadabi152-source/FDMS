from django.contrib import admin

from .models import Distribution, FertilizerOrder, FertilizerOrderItem


class FertilizerOrderItemInline(admin.TabularInline):
    model = FertilizerOrderItem
    extra = 0
    can_delete = False
    readonly_fields = (
        'product_type',
        'quantity',
        'unit_price',
        'subtotal',
        'unit',
    )

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(FertilizerOrder)
class FertilizerOrderAdmin(admin.ModelAdmin):
    list_display = (
        'order_number',
        'farmer',
        'total_amount',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')

    search_fields = (
        'order_number',
        'farmer__full_name',
        'farmer__farmer_code',
    )

    readonly_fields = (
        'order_number',
        'farmer',
        'total_amount',
        'status',
        'created_at',
    )

    inlines = [FertilizerOrderItemInline]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return True

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Distribution)
class DistributionAdmin(admin.ModelAdmin):
    list_display = (
        'farmer',
        'fertilizer',
        'quantity',
        'distribution_date',
        'status',
    )

    list_filter = ('status', 'distribution_date')

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
