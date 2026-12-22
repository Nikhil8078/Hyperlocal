from django.urls import path
from .views import inventory_management

urlpatterns = [
    path('store_owner/inventory/',inventory_management,name="inventory_management"),
    
]