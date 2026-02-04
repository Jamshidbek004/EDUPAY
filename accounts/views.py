from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserLoginForm, UserCreateForm
from .models import User
from django.contrib.auth.decorators import login_required

# --- Login / Logout ---
def user_login(request):
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.role == 'ADMIN':
                return redirect('admin_dashboard')
            elif user.role == 'TEACHER':
                return redirect('teacher_dashboard')
            else:
                return redirect('student_dashboard')
        else:
            messages.error(request, "Login yoki parol xato")
    else:
        form = UserLoginForm()
    return render(request, 'accounts/login.html', {'form': form})

def user_logout(request):
    logout(request)
    return redirect('login')

# --- Superadmin orqali foydalanuvchi yaratish ---
@login_required
def create_user(request):
    if not request.user.is_admin():
        messages.error(request, "Ruxsat yo'q")
        return redirect('login')

    if request.method == 'POST':
        form = UserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Foydalanuvchi yaratildi")
            return redirect('admin_dashboard')
    else:
        form = UserCreateForm()

    # return render(...)  <- alohida HTML kerak emas, modal yoki panel orqali ishlaydi
    return {'form': form}  # views ichida context sifatida ishlatiladi


from django.contrib.auth.decorators import login_required

@login_required
def home(request):
    user = request.user
    if user.is_admin():
        return redirect('admin_dashboard')
    elif user.is_teacher():
        return redirect('teacher_dashboard')
    else:
        return redirect('student_dashboard')