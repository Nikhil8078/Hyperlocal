from django.shortcuts import render

# Create your views here.
def store_management(request):
    return render(request, "store_owner/store_management.html")

def store_list(request):
    return render(request, "customer/store_list.html")

def admin_stores(request):
    return render(request, "admin/admin_store.html")

def store_profile(request):
    return render(request,"store_owner/store_profile.html")

    