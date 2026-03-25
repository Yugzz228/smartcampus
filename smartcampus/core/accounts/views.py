from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from .forms import SignupForm

def home(request):
    return HttpResponse("Welcome 🚀")

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignupForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard')
            return redirect('student_dashboard')

    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def student_dashboard(request):
    return HttpResponse("Student Dashboard 🎓")

def admin_dashboard(request):
    return HttpResponse("Admin Dashboard 🛠️")