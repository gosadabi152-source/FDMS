from rest_framework import serializers
from django.db.models import Sum
from .models import StockTransaction
from fertilizers.models import Fertilizer


class StockTransactionSerializer(serializers.ModelSerializer):
    fertilizer_name = serializers.CharField(
        source='fertilizer.name',
        read_only=True
    )

    class Meta:
        model = StockTransaction
        fields = [
            'id',
            'fertilizer',
            'fertilizer_name',
            'transaction_type',
            'quantity',
            'description',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be greater than zero."
            )
        return value

    def validate(self, data):
        fertilizer = data.get('fertilizer')
        transaction_type = data.get('transaction_type')
        quantity = data.get('quantity')

        if transaction_type == 'OUT':
            total_in = StockTransaction.objects.filter(
                fertilizer=fertilizer,
                transaction_type='IN'
            ).aggregate(total=Sum('quantity'))['total'] or 0

            total_out = StockTransaction.objects.filter(
                fertilizer=fertilizer,
                transaction_type='OUT'
            ).aggregate(total=Sum('quantity'))['total'] or 0

            available = fertilizer.quantity + total_in - total_out

            if quantity > available:
                raise serializers.ValidationError(
                    f"Insufficient stock. Available: {available} Kg."
                )

        return data


from .models import WarehouseStock


class WarehouseStockSerializer(serializers.ModelSerializer):
    warehouse_name = serializers.CharField(
        source='warehouse.name',
        read_only=True
    )
    fertilizer_name = serializers.CharField(
        source='fertilizer.name',
        read_only=True
    )
    fertilizer_code = serializers.CharField(
        source='fertilizer.fertilizer_code',
        read_only=True
    )

    class Meta:
        model = WarehouseStock
        fields = [
            'id',
            'warehouse',
            'warehouse_name',
            'fertilizer',
            'fertilizer_name',
            'fertilizer_code',
            'quantity',
            'updated_at',
        ]
        read_only_fields = ['id', 'updated_at']

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'Stock quantity must be greater than zero.'
            )
        return value

    def validate_warehouse(self, warehouse):
        if not warehouse.is_active:
            raise serializers.ValidationError(
                'Cannot add stock to an inactive warehouse.'
            )
        return warehouse

    def validate(self, data):
        warehouse = data.get('warehouse')
        fertilizer = data.get('fertilizer')

        if warehouse and fertilizer:
            duplicate = WarehouseStock.objects.filter(
                warehouse=warehouse,
                fertilizer=fertilizer
            )

            if self.instance:
                duplicate = duplicate.exclude(pk=self.instance.pk)

            if duplicate.exists():
                raise serializers.ValidationError(
                    'This fertilizer already has a record in this warehouse.'
                )

        return data
