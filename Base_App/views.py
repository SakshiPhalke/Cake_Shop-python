from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required

from .models import (
    Category,
    Cake,
    Feedback,
    ItemsList,
    Item,
    Customer,
    Cart
)

# ================= HOME =================
def HomeView(request):
    categories = Category.objects.all()
    cakes = Cake.objects.filter(is_available=True)
    reviews = Feedback.objects.all().order_by('-created_at')

    return render(request, 'home.html', {
        'list': categories,
        'items': cakes,
        'review': reviews
    })


# ================= STATIC PAGES =================
def AboutView(request):
    return render(request, 'about.html')


def ItemView(request):
    return render(request, 'items.html', {
        'item_list': ItemsList.objects.all(),
        'items': Item.objects.all()
    })


def OrderCakeView(request):
    return render(request, 'book_cake.html')


def Feedback_Form(request):
    return render(request, 'feedback.html')


# ================= AUTH =================
def loginView(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username"),
            password=request.POST.get("password")
        )
        if user:
            login(request, user)
            return redirect('Home')
        messages.error(request, "Invalid Username or Password")
    return render(request, "login.html")


def signupView(request):
    return render(request, "signup.html")


def logoutView(request):
    logout(request)
    return redirect("login")


# ================= ADD TO CART =================
@login_required
def add_to_cart(request, id):
    if request.method == "POST":

        # cake मिळव
        cake = get_object_or_404(Cake, id=id, is_available=True)

        # customer मिळव / create कर
        customer, _ = Customer.objects.get_or_create(user=request.user)

        # cart item मिळव / create कर
        cart_item, created = Cart.objects.get_or_create(
            customer=customer,
            cake=cake
        )

        # जर आधीपासून असेल तर quantity वाढव
        if not created:
            cart_item.quantity += 1
            cart_item.save()

        return JsonResponse({
            "message": "Cake cart मध्ये add झाला 🎂"
        })

    return JsonResponse({"message": "Invalid request"}, status=400)


# ================= CART PAGE =================
@login_required
def cart_page(request):
    customer = Customer.objects.get(user=request.user)
    cart_items = Cart.objects.filter(customer=customer)

    total = 0
    for item in cart_items:
        total += item.cake.price * item.quantity

    return render(request, "cart.html", {
        "cart_items": cart_items,
        "total": total
    })
