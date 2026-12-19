from django.urls import path
from .views import  store_management,store_list

urlpatterns = [
    path('store_owner/store_management/', store_management, name="store_list"),
    path('customer/store_list/', store_list, name="store_list")


]