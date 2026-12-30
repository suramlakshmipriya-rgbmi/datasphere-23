
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

from .forms import StudentRegisterForm


def home(request):
    return render(request, 'classroom/index.html')


def module1(request):
    return render(request, 'classroom/module1.html')


def module2(request):
    return render(request, 'classroom/module2.html')


def register(request):
    if request.method == 'POST':
        form = StudentRegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = StudentRegisterForm()

    return render(request, 'classroom/register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'classroom/login.html', {'form': form})


def user_logout(request):
    if request.method == 'POST':
        logout(request)

    return redirect('home')


@login_required
def dashboard(request):
    return render(request, 'classroom/dashboard.html')
