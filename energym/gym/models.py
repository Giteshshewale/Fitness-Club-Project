"""
models.py – Energym Fitness Club Management System
Maps every PHP/MySQL table to a Django ORM model.

PHP table  →  Django model
-----------   ----------------
tbluser     →  UserProfile  (extends Django's built-in User)
tblcategory →  Category
tblpackage  →  Package
tblcart     →  CartItem
tbladdress  →  Address
tblfeedback →  Feedback
"""

from django.db import models
from django.contrib.auth.models import User


# ---------------------------------------------------------------------------
# UserProfile – extends Django's built-in User with gym-specific fields
# (mirrors tbluser columns: firstname, lastname, email, upass, gender,
#  phone, pfitness, typefood, rate, height, weight, food)
# ---------------------------------------------------------------------------
class UserProfile(models.Model):
    FITNESS_GOAL_CHOICES = [
        ('Lose weight',        'Lose Weight'),
        ('Build muscle',       'Build Muscle'),
        ('Maintain fitness',   'Maintain Fitness'),
        ('Improve flexibility','Improve Flexibility'),
    ]
    FOOD_TYPE_CHOICES = [
        ('Veg',     'Vegetarian'),
        ('Non Veg', 'Non-Vegetarian'),
    ]
    FITNESS_LEVEL_CHOICES = [
        ('Beginner',     'Beginner'),
        ('Intermediate', 'Intermediate'),
        ('Pro',          'Pro'),
    ]
    GENDER_CHOICES = [
        ('Male',   'Male'),
        ('Female', 'Female'),
    ]

    user         = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    gender       = models.CharField(max_length=10, choices=GENDER_CHOICES, default='Male')
    phone        = models.CharField(max_length=15)
    pfitness     = models.CharField(max_length=30, choices=FITNESS_GOAL_CHOICES,
                                    verbose_name='Fitness Goal', default='Maintain fitness')
    typefood     = models.CharField(max_length=10, choices=FOOD_TYPE_CHOICES,
                                    verbose_name='Food Type', default='Veg')
    rate         = models.CharField(max_length=20, choices=FITNESS_LEVEL_CHOICES,
                                    verbose_name='Current Fitness Level', default='Beginner')
    height       = models.FloatField(default=0.0, help_text='Height in metres')
    weight       = models.FloatField(default=0.0, help_text='Weight in kg')
    food         = models.TextField(blank=True, null=True,
                                    verbose_name='Diet Recommendation')

    def __str__(self):
        return f"{self.user.get_full_name()} – {self.user.email}"

    class Meta:
        verbose_name        = 'User Profile'
        verbose_name_plural = 'User Profiles'


# ---------------------------------------------------------------------------
# Category – mirrors tblcategory (cid, cname)
# ---------------------------------------------------------------------------
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name='Category Name')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'


# ---------------------------------------------------------------------------
# Package – mirrors tblpackage (pid, pname, pprice, pdprice, pdesc,
#           pvideo, pimage, pmonth, cid)
# ---------------------------------------------------------------------------
class Package(models.Model):
    category       = models.ForeignKey(Category, on_delete=models.SET_NULL,
                                       null=True, blank=True, related_name='packages')
    name           = models.CharField(max_length=200, verbose_name='Package Name')
    price          = models.DecimalField(max_digits=10, decimal_places=2,
                                         verbose_name='Original Price')
    discount_price = models.DecimalField(max_digits=10, decimal_places=2,
                                         verbose_name='Discounted Price')
    description    = models.TextField(verbose_name='Package Description', blank=True)
    video          = models.CharField(max_length=500, blank=True,
                                      verbose_name='Video URL / Embed Code')
    image = models.CharField(max_length=255, blank=True, null=True, verbose_name='Package Image')
    months         = models.PositiveIntegerField(default=1,
                                                  verbose_name='Duration (months)')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name        = 'Package'
        verbose_name_plural = 'Packages'


# ---------------------------------------------------------------------------
# CartItem – mirrors tblcart (cartid, uid, pid, ddate, ttime, status, paid)
# ---------------------------------------------------------------------------
class CartItem(models.Model):
    STATUS_CHOICES = [
        ('Order Placed', 'Order Placed'),
        ('Processing',   'Processing'),
        ('Completed',    'Completed'),
    ]

    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart_items')
    package    = models.ForeignKey(Package, on_delete=models.CASCADE, related_name='cart_items')
    quantity   = models.PositiveIntegerField(default=1)
    date_added = models.DateField(auto_now_add=True)
    time_added = models.TimeField(auto_now_add=True)
    status     = models.CharField(max_length=20, choices=STATUS_CHOICES,
                                   default='Order Placed')
    paid       = models.BooleanField(default=False)

    def get_total(self):
        return self.package.discount_price * self.quantity

    def __str__(self):
        return f"{self.user.username} – {self.package.name} ({'Paid' if self.paid else 'Unpaid'})"

    class Meta:
        verbose_name        = 'Cart Item'
        verbose_name_plural = 'Cart Items'


# ---------------------------------------------------------------------------
# Address – mirrors tbladdress (aid, aname, uid)
# ---------------------------------------------------------------------------
class Address(models.Model):
    user    = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    address = models.TextField(verbose_name='Address')

    def __str__(self):
        return f"{self.user.username}: {self.address[:50]}"

    class Meta:
        verbose_name_plural = 'Addresses'


# ---------------------------------------------------------------------------
# Feedback – mirrors tblfeedback (fid, fname, uid)
# ---------------------------------------------------------------------------
class Feedback(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='feedbacks')
    feedback   = models.TextField(verbose_name='Feedback')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback by {self.user.username} on {self.created_at:%Y-%m-%d}"

    class Meta:
        verbose_name_plural = 'Feedbacks'
        ordering = ['-created_at']
