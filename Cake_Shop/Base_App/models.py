from django.db import models
from django.contrib.auth.models import User

# =======================
# Category Table
# =======================
class Category(models.Model):
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='category/')

    def __str__(self):
        return self.name


# =======================
# Cake / Product Table
# =======================
class Cake(models.Model):
    category = models.ForeignKey(Category, related_name="cakes", on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    description = models.TextField()
    price = models.IntegerField()
    weight = models.CharField(max_length=20, default="500gm")
    image = models.ImageField(upload_to='cakes/')
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


# =======================
# Customer Table
# =======================
class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return self.user.username


# =======================
# Cart Table
# =======================
class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    cake = models.ForeignKey(Cake, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.cake.name} - {self.quantity}"


# =======================
# Order Table
# =======================
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    cake = models.ForeignKey(Cake, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    total_price = models.IntegerField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=20,
        choices=(
            ("Pending", "Pending"),
            ("Confirmed", "Confirmed"),
            ("Delivered", "Delivered"),
        ),
        default="Pending"
    )

    def __str__(self):
        return f"Order #{self.id} - {self.customer.user.username}"


# =======================
# Items List Table
# =======================
class ItemsList(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='itemslist/')

    def __str__(self):
        return self.title


# =======================
# Items Table
# =======================
class Item(models.Model):
    list = models.ForeignKey(ItemsList, related_name="items", on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    price = models.IntegerField()
    image = models.ImageField(upload_to='items/')

    def __str__(self):
        return self.name


# =======================
# About Us Table
# =======================
class AboutUs(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='about/')

    def __str__(self):
        return self.title


# =======================
# Feedback Table
# =======================
class Feedback(models.Model):
    name = models.CharField(max_length=80)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# =======================
# Book Cake Table
# =======================
class BookCake(models.Model):
    name = models.CharField(max_length=80)
    phone = models.CharField(max_length=15)
    date = models.DateField()
    time = models.TimeField()
    person_count = models.IntegerField()
    message_on_cake = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.date}"
