from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.core.mail import send_mail



def login(request):

    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        User = authenticate(request,username=username,password=password)
        if User is not None:
            auth_login(request, User)
            return redirect('customer/dashboard')
        messages.error(request, 'Invalid username or password.')
        return redirect('login')
    
    return render(request, "login.html")


def register(request):
    if request.method == 'POST':
        username = request.POST['name']
        email = request.POST['email']
        password = request.POST['password']
        confirm = request.POST['confirm']
        

        if password != confirm:
            messages.error(request, 'Not registered: passwords do not match.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('register')

        User.objects.create_user(
            username=username,
            email=email,
            password=password,
            
        )

        send_mail(
            'Registration Successful',
            f'Hi {username},You have sucessfully Registered',
            None,
            [ email],
        )

        messages.success(request, 'Registered successfully. Please login.')
        return redirect('login')

    return render(request, "register.html")

def logout(request):
    auth_logout(request)
    return redirect('login')

def customer_dashboard(request):
    return render(request, "customer/dashboard.html")


def owner_dashboard(request):
    return render(request, "store_owner/dashboard.html")

def admin_dashboard(request):
    return render(request,"admin/dashboard.html")

def admin_customers(request):
    return render(request, "admin/customer_list.html")

def profile(request):
    return render(request,"profile.html")







