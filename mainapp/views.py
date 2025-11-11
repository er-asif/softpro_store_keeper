from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


# Create your views here.
def index(request):
    return render(request,"mainapp/index.html")


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request,f"Welcome {user.name}")
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'mainapp/login.html')


def user_logout(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, "Logged out successfully")
    else:
        messages.info(request, "You are not logged in")
    return redirect('login')
