from django.contrib import admin
from django.urls import path
from Base_App import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Main pages
    path('', views.HomeView, name='Home'),
    path('about/', views.AboutView, name='About'),
    path('items/', views.ItemView, name='Menu'),
    path('book_cake/', views.OrderCakeView, name='Book_Cake'),
    path('feedback/', views.Feedback_Form, name='Feedback_Form'),

    # Login / Signup
    path('login/', views.loginView, name='login'),
    path('signup/', views.signupView, name='signup'),

    # LOGOUT (IMPORTANT)
    path('logout/', views.logoutView, name='logout'),
]
