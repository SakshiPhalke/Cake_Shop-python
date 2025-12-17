from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def HomeView(request):
    context = {
        'list': [],
        'items': [],
        'review': [],
    }
    return render(request, 'home.html', context)


def AboutView(request):
    return render(request, 'about.html')


def ItemView(request):
    return render(request, 'items.html')


def OrderCakeView(request):
    return render(request, 'book_cake.html')


def Feedback_Form(request):
    return render(request, 'feedback.html')


# ============================
# LOGIN VIEW
# ============================
def loginView(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('Home')
        else:
            messages.error(request, "Invalid Username or Password")
            return redirect("login")

    return render(request, "login.html")


# ============================
# SIGNUP VIEW
# ============================
def signupView(request):
    return render(request, "signup.html")


# ============================
# LOGOUT VIEW
# ============================
def logoutView(request):
    logout(request)
    return redirect("login")
