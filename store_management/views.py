from django.shortcuts import render

# Create your views here.
def store_management(request):
    return render(request, "store_owner/store_management.html")

def store_list(request):
    return render(request, "customer/store_list.html")