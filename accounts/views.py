from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import login, authenticate
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.contrib import messages

def custom_login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.first_name == 'student':
                return redirect('student_index')
            elif user.first_name == 'warden':
                return redirect('core:admin_index_main')
            else:
                messages.error(request, "User role is undefined. Contact admin.")
                return redirect('login')

        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})

from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('login')  # or wherever you want to redirect after logout
def student_index(request):
    return render(request, 'student/studentindex.html')  # or another template


from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from django.contrib import messages

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. Please log in.')
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


from django.contrib.auth.decorators import login_required

@login_required
def redirect_after_login(request):
    if request.user.first_name == 'student':
        return redirect('student:student_index')
    elif request.user.first_name == 'warden':
        return redirect('warden:admin_indexmain')
    else:
        return redirect('/')  # fallback
