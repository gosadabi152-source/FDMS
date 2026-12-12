from rest_framework import generics
from .models import Farmer
from .serializers import FarmerSerializer


class FarmerListCreateAPIView(generics.ListCreateAPIView):
    queryset = Farmer.objects.all()
    serializer_class = FarmerSerializer


class FarmerDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Farmer.objects.all()
    serializer_class = FarmerSerializer
