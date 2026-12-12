from django.urls import path
from .views import FarmerListCreateAPIView

urlpatterns = [
    path(
        'farmers/',
        FarmerListCreateAPIView.as_view(),
        name='farmer-list-create'
    ),

