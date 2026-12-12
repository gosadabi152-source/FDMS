from django.urls import path
from .views import FarmerListCreateAPIView, FarmerDetailAPIView

urlpatterns = [
    path(
        'farmers/',
        FarmerListCreateAPIView.as_view(),
        name='farmer-list-create'
    ),
    path(
        'farmers/<int:pk>/',
        FarmerDetailAPIView.as_view(),
        name='farmer-detail'
    ),
]
