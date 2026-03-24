from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from  django.contrib.auth. decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

@login_required(login_url='/login/')
def dashboard(request):
    return render(request, 'dashboard.html')

def signup_page(request):
    if request.method == 'POST':
        
        uname = request.POST.get('fullname')
        uemail = request.POST.get('email')
        upass = request.POST.get('password')
        uconfirm = request.POST.get('confirm-password')

        if upass == uconfirm:
            
            User.objects.create_user(username=uemail, email=uemail, password=upass, first_name=uname)
            messages.success(request, "Account created successfully!")
            return redirect('login')
        else:
            messages.error(request, "Passwords do not match!")
            
    return render(request, 'signup.html')


def login_page(request):
    if request.method == 'POST':
        uemail = request.POST.get('email')
        upass = request.POST.get('password')
        
        
        user = authenticate(request, username=uemail, password=upass)
        
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid email or password")

    return render(request, 'login.html')


@login_required(login_url='/login/') 
def cart_page(request): 
    return render(request, 'cart.html')


@login_required(login_url='/login/')
def payment_page(request):
   
    return render(request, 'payment.html')


@login_required(login_url='/login/')
def logout_page(request):
    logout(request)
    return render(request, 'login.html')