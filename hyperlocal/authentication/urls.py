from django.urls import path
from .views import login,register,customer_dashboard,owner_dashboard,admin_dashboard,logout,admin_customers,profile
urlpatterns = [
    path('login/',login,name="login"),
    path('register/',register,name="register"),
    path('customer/dashboard/',customer_dashboard,name="customer/dashboard"),
    path('logout/',logout, name="logout"),
    path('store_owner/dashboard/',owner_dashboard,name="store_owner/dashboard"),
    path('admin/dashboard/',admin_dashboard,name="admin_dashboard"),
    path('admin/customer_list/',admin_customers,name="admin_customers"),
    path('profile/',profile,name="profile")
]
