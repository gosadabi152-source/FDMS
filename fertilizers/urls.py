from django.urls import path

from .views import (
    FertilizerListCreateAPIView,
    FertilizerDetailAPIView,
    FertilizerPriceListAPIView,
)

urlpatterns = [
    path(
        'fertilizers/',
        FertilizerListCreateAPIView.as_view(),
        name='fertilizer-list-create'
    ),
    path(
        'fertilizers/<int:pk>/',
        FertilizerDetailAPIView.as_view(),
        name='fertilizer-detail'
    ),
    path(
        'fertilizer-prices/',
        FertilizerPriceListAPIView.as_view(),
        name='fertilizer-price-list'
    ),
]
