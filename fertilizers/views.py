from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Fertilizer, FertilizerPrice
from .serializers import FertilizerSerializer


class FertilizerListCreateAPIView(generics.ListCreateAPIView):
    queryset = Fertilizer.objects.all().order_by('-created_at')
    serializer_class = FertilizerSerializer


class FertilizerDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Fertilizer.objects.all()
    serializer_class = FertilizerSerializer


class FertilizerPriceListAPIView(APIView):
    def get(self, request):
        prices = FertilizerPrice.objects.all().order_by('product_type')

        data = [
            {
                'product_type': price.product_type,
                'product_name': price.get_product_type_display(),
                'price_per_quintal': str(price.price_per_quintal),
                'unit': 'Qtl'
            }
            for price in prices
        ]

        return Response(data)
