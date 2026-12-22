from django.urls import path
from .views import  store_management,store_list,admin_stores,store_profile

urlpatterns = [
    path('store_owner/store_management/', store_management, name="storeowner_store_list"),
    path('customer/store_list/', store_list, name="customer_store_list"),
    path('admin/admin_store/', admin_stores, name="admin_stores"),
    path('store_owner/store_profile/',store_profile,name="store_owner_profile"),

]