from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.conf import settings
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib.auth import logout
from django.views.decorators.http import require_POST

# Lab 12 - Task 1: Register
def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'You have successfully registered')
            return redirect('/users/login')
        else:
            messages.error(request, 'Registration failed. Please check your information.')
    else:
        form = UserCreationForm()

    return render(request, 'usermodule/register.html', {'form': form})

# Lab 12 - Task 2: Login
def login_user(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'Login successfully')

            next_url = request.GET.get('next')

            if next_url and url_has_allowed_host_and_scheme(
                next_url, allowed_hosts={request.get_host()},
                require_https=request.is_secure()
            ):
                return redirect(next_url)

            return redirect(settings.LOGIN_REDIRECT_URL)
        else:
            messages.error(request, 'Invalid username or password')
    else:
        form = AuthenticationForm()

    return render(request, 'usermodule/login.html', {'form': form})

# Lab 12 - Task 4: Logout
@require_POST
def logout_user(request):
    logout(request)
    messages.success(request, 'You have successfully logged out')
    return redirect(settings.LOGOUT_REDIRECT_URL)