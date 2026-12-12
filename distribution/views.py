from rest_framework import generics, serializers
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from .models import Distribution, FertilizerOrder
from .serializers import (
    DistributionSerializer,
    FertilizerOrderSerializer,
)


class DistributionListAPIView(generics.ListAPIView):
    queryset = Distribution.objects.select_related(
        'farmer', 'fertilizer'
    ).all().order_by('-created_at')

    serializer_class = DistributionSerializer
    permission_classes = [IsAdminUser]


class FertilizerOrderListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = FertilizerOrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if not hasattr(self.request.user, 'farmer_record'):
            return FertilizerOrder.objects.none()

        return FertilizerOrder.objects.filter(
            farmer=self.request.user.farmer_record
        ).prefetch_related('items').order_by('-created_at')

    def perform_create(self, serializer):
        if not hasattr(self.request.user, 'farmer_record'):
            raise serializers.ValidationError(
                'Only farmer accounts can create fertilizer orders.'
            )

        serializer.save()
