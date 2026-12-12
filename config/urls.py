from django.contrib import admin
from django.urls import path, include
from .views import home

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('payments/', include('payments.urls')),
    path('api/', include('inventory.urls')),
    path('api/', include('farmers.urls')),
    path('api/', include('fertilizers.urls')),
    path('api/', include('distribution.urls')),
    path('', home, name='home'),
]
