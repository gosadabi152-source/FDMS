from django.contrib import admin
from .models import Farmer


@admin.register(Farmer)
class FarmerAdmin(admin.ModelAdmin):
    list_display = (
        'farmer_code',
        'full_name',
        'phone',
        'user',
        'region',
        'woreda',
    )

    search_fields = (
        'farmer_code',
        'full_name',
        'phone',
        'user__username',
    )

    list_filter = ('region', 'woreda')

    def has_delete_permission(self, request, obj=None):
        return False
