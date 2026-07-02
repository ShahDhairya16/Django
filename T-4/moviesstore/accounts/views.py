from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from django.contrib.auth import logout
from django.contrib.auth.decorators import login_required
def register(request):
    if request.method == 'POST':
        email = request.POST['email']
        name = request.POST['username']
        password = request.POST['password']
        if (user.objects.filter(username=name)).exists():
            return render(request, "register.html", {
                "error": "Username already exists"
            })
        user = User.objects.create_user(
            username = name,
            email = email,
            password = password 
        )

        user.save()
        return redirect('login')
    return render(request, 'register.html')

def login(request):
    if request.method == 'POST':
        name = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=name, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {
                "error": "Invalid credentials"
            })
    return render(request, 'login.html')

def logout_user(request):
    logout(request)
    return redirect('welcome')

def dashboard(request):
    print(request.user.username)
    print(request.user.email)

    return render(request, "dashboard.html")



@login_required(login_url='login')
def home(request):
    return render(request, "home.html")
# Create your views here.
