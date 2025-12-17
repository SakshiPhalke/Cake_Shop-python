from django.contrib import admin
from Base_App.models import (
    Category, Cake, Customer, Cart, Order,
    ItemsList, Item, AboutUs, Feedback, BookCake
)

# ============================
# Register All Models in Admin
# ============================

admin.site.register(Category)
admin.site.register(Cake)
admin.site.register(Customer)
admin.site.register(Cart)
admin.site.register(Order)
admin.site.register(ItemsList)
admin.site.register(Item)
admin.site.register(AboutUs)
admin.site.register(Feedback)
admin.site.register(BookCake)
