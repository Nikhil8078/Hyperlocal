from django.contrib.auth import login
from django.shortcuts import redirect, render

from .forms import RegisterForm



def home(request):
    return render(request, "home.html")

