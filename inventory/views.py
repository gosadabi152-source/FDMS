from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from .models import StockTransaction
from .serializers import StockTransactionSerializer
from fertilizers.models import Fertilizer


class StockTransactionListCreateAPIView(generics.ListCreateAPIView):
    queryset = StockTransaction.objects.select_related(
        'fertilizer'
    ).order_by('-created_at')

    serializer_class = StockTransactionSerializer


class StockBalanceAPIView(APIView):
    def get(self, request):
        fertilizers = Fertilizer.objects.all()
        results = []

        for fertilizer in fertilizers:
            total_in = StockTransaction.objects.filter(
                fertilizer=fertilizer,
                transaction_type='IN'
            ).aggregate(total=Sum('quantity'))['total'] or 0

            total_out = StockTransaction.objects.filter(
                fertilizer=fertilizer,
                transaction_type='OUT'
            ).aggregate(total=Sum('quantity'))['total'] or 0

            results.append({
                'fertilizer_id': fertilizer.id,
                'fertilizer_name': fertilizer.name,
                'fertilizer_code': fertilizer.fertilizer_code,
                'total_in': total_in,
                'total_out': total_out,
                'opening_stock': fertilizer.quantity,
                'available_stock': fertilizer.quantity + total_in - total_out,
                'unit': fertilizer.unit,
            })

        return Response(results)


from .models import WarehouseStock
from .serializers import WarehouseStockSerializer


class WarehouseStockListCreateAPIView(generics.ListCreateAPIView):
    queryset = WarehouseStock.objects.select_related(
        'warehouse', 'fertilizer'
    ).all().order_by('warehouse__code', 'fertilizer__fertilizer_code')

    serializer_class = WarehouseStockSerializer
