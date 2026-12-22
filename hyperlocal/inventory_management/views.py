from django.shortcuts import render

# Create your views here.
def inventory_management(request):
    return render(request,"store_owner/inventory.html")