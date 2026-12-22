from django.urls import path
from .views import product_list,add_product,edit_product,delete_product,admin_products,admin_categories,customer_products,product_detail

urlpatterns = [
    path('store_owner/product_list/',product_list,name="product_list"),
    path('store_owner/add_product/',add_product,name="add_product"),
    path('store_owner/edit_product/',edit_product,name="edit_product"),
    path('store_owner/delete_product/',delete_product,name="delete_product"),
    path('admin/admin_products/',admin_products,name="admin_products"),
    path('admin/admin_categories/',admin_categories,name="admin_categories"),
    path('customer/product_list/',customer_products,name="customer_products"),
    path('customer/product_detail/',product_detail,name="product_detail")
    
    
]
