from django.urls import path
from .views import login,register,dashboard,logout,admin_stores
urlpatterns = [
    path('login/',login,name="login"),
    path('register/',register,name="register"),
    path('customer/dashboard/', dashboard, name="dashboard"),
    path('logout/',logout, name="logout"),
    path('admin/admin_store/', admin_stores, name="admin_stores"),
]