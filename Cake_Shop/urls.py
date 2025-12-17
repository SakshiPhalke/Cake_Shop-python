from django.contrib import admin
from django.urls import path
from Base_App import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.HomeView, name='Home'),
    path('about/', views.AboutView, name='About'),
    path('items/', views.ItemView, name='Menu'),
    path('book_cake/', views.OrderCakeView, name='Book_Cake'),
    path('feedback/', views.Feedback_Form, name='Feedback_Form'),

    path('login/', views.loginView, name='login'),
    path('signup/', views.signupView, name='signup'),
    path('logout/', views.logoutView, name='logout'),
path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
path('cart/', views.cart_page, name='cart'),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
