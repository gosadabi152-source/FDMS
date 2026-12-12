from django.urls import path
from .views import (
    StockTransactionListCreateAPIView,
    StockBalanceAPIView,
    WarehouseStockListCreateAPIView,
)

urlpatterns = [
    path(
        'stock-transactions/',
        StockTransactionListCreateAPIView.as_view(),
        name='stock-transaction-list-create'
    ),
    path(
        'stock-balance/',
        StockBalanceAPIView.as_view(),
        name='stock-balance'
    ),
    path(
        'warehouse-stocks/',
        WarehouseStockListCreateAPIView.as_view(),
        name='warehouse-stock-list-create'
    ),
]
