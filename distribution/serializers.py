from decimal import Decimal

from django.db import transaction
from rest_framework import serializers

from .models import Distribution, FertilizerOrder, FertilizerOrderItem
from fertilizers.models import FertilizerPrice


class DistributionSerializer(serializers.ModelSerializer):
    farmer_name = serializers.CharField(
        source='farmer.full_name',
        read_only=True
    )
    fertilizer_name = serializers.CharField(
        source='fertilizer.name',
        read_only=True
    )

    class Meta:
        model = Distribution
        fields = [
            'id', 'farmer', 'farmer_name',
            'fertilizer', 'fertilizer_name',
            'quantity', 'distribution_date',
            'status', 'created_at',
        ]
        read_only_fields = ['id', 'created_at', 'status']


class FertilizerOrderItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FertilizerOrderItem
        fields = [
            'id', 'product_type', 'quantity',
            'unit_price', 'subtotal', 'unit',
        ]
        read_only_fields = [
            'id', 'unit_price', 'subtotal', 'unit',
        ]

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'Quantity must be greater than zero.'
            )
        return value


class FertilizerOrderSerializer(serializers.ModelSerializer):
    items = FertilizerOrderItemSerializer(many=True)

    class Meta:
        model = FertilizerOrder
        fields = [
            'id', 'order_number', 'farmer',
            'items', 'total_amount', 'status', 'created_at',
        ]
        read_only_fields = [
            'id', 'order_number', 'farmer',
            'total_amount', 'status', 'created_at',
        ]

    def validate_items(self, items):
        if not items:
            raise serializers.ValidationError(
                'At least one fertilizer is required.'
            )

        product_types = [item['product_type'] for item in items]

        if len(product_types) != len(set(product_types)):
            raise serializers.ValidationError(
                'Each fertilizer can be added only once.'
            )

        request = self.context.get('request')

        if request is None or not hasattr(request.user, 'farmer_record'):
            raise serializers.ValidationError(
                'A valid farmer account is required.'
            )

        farmer = request.user.farmer_record

        allocation_rates = {
            'UREA': Decimal('1'),
            'DAP': Decimal('2'),
        }

        for item in items:
            product_type = item['product_type']
            quantity = item['quantity']
            rate = allocation_rates[product_type]
            maximum = farmer.farm_area * rate

            if quantity > maximum:
                raise serializers.ValidationError({
                    'items': (
                        f'{product_type}: Your land is {farmer.farm_area} '
                        f'hectares. Maximum allowed is {maximum} Qtl.'
                    )
                })

        return items

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop('items')
        farmer = self.context['request'].user.farmer_record

        order = FertilizerOrder.objects.create(farmer=farmer)

        total = Decimal('0.00')

        for item_data in items_data:
            product_type = item_data['product_type']
            quantity = item_data['quantity']

            try:
                price = FertilizerPrice.objects.get(
                    product_type=product_type
                )
            except FertilizerPrice.DoesNotExist:
                raise serializers.ValidationError({
                    'product_type': f'Price not configured for {product_type}.'
                })

            unit_price = price.price_per_quintal
            subtotal = quantity * unit_price
            total += subtotal

            FertilizerOrderItem.objects.create(
                order=order,
                product_type=product_type,
                quantity=quantity,
                unit_price=unit_price,
                subtotal=subtotal,
                unit='Qtl',
            )

        order.total_amount = total
        order.save(update_fields=['total_amount'])

        return order
