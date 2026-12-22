from django.shortcuts import render

# Create your views here.
def product_list(request):
    return render(request, "store_owner/product_list.html")

def add_product(request):
    return render(request,"store_owner/add_product.html")

def edit_product(request):
    return render(request,"store_owner/edit_product.html")

def delete_product(request):
    return render(request,"store_owner/delete_product.html")

def admin_products(request):
    return render(request, "admin/admin_products.html")

def admin_categories(request):
    return render(request, "admin/admin_categories.html")

def customer_products(request):
    return render(request,"customer/product_list.html")

def product_detail(request):
    return render(request,"customer/product_detail.html")