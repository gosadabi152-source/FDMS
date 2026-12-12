from rest_framework import serializers
from .models import Fertilizer


class FertilizerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fertilizer
        fields = [
            'id',
            'name',
            'fertilizer_code',
            'product_type',
            'quantity',
            'unit',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']

    def validate_unit(self, value):
        if value.lower() != 'qtl':
            raise serializers.ValidationError(
                "Only Qtl (Quintal) is allowed."
            )
        return 'Qtl'

    def validate_quantity(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Quantity cannot be negative."
            )
        return value
