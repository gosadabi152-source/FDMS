from django.urls import path
from .views import (
    DistributionListAPIView,
    FertilizerOrderListCreateAPIView,
)

urlpatterns = [
    path(
        'distributions/',
        DistributionListAPIView.as_view(),
        name='distribution-list'
    ),
    path(
        'orders/',
        FertilizerOrderListCreateAPIView.as_view(),
        name='fertilizer-order-list-create'
    ),
]
