from django.urls import path
from . import views

urlpatterns = [
    path('', views.payment_list, name='payment_list'),
    path('submit/', views.submit_payment, name='submit_payment'),
]
