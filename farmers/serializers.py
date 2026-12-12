from rest_framework import serializers
from .models import Farmer


class FarmerSerializer(serializers.ModelSerializer):

    class Meta:
        model = Farmer

        fields = [
            'id',
            'farmer_code',
            'full_name',
            'phone',
            'region',
            'woreda',
            'kebele',
            'farm_area',
            'registered_at',
        ]

        read_only_fields = ['id', 'registered_at']