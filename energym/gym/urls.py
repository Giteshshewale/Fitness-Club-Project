"""
urls.py – Energym Fitness Club

PHP file          →  URL pattern
---------            -----------
index.php         →  /
register.php      →  /register/
login.php         →  /login/
logout.php        →  /logout/
welcome.php       →  /welcome/
viewdetails.php   →  /package/<pk>/
viewcart.php      →  /cart/
delete.php        →  /cart/delete/<pk>/
address.php       →  /address/
addaddress.php    →  /address/add/
bill.php          →  /bill/  or  /bill/<address_id>/
thankyou.php      →  /thank-you/
orders.php        →  /orders/
bmi.php           →  /bmi/
feedback.php      →  /feedback/
"""

from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('',                         views.home,             name='home'),
    path('register/',                views.register,         name='register'),
    path('login/',                   views.user_login,       name='login'),
    path('logout/',                  views.user_logout,      name='logout'),

    # Authenticated – Products
    path('welcome/',                 views.welcome,          name='welcome'),
    path('package/<int:pk>/',        views.view_details,     name='view_details'),

    # Authenticated – Cart & Checkout
    path('cart/',                    views.view_cart,        name='view_cart'),
    path('cart/delete/<int:pk>/',    views.delete_cart_item, name='delete_cart_item'),
    path('address/',                 views.address_list,     name='address_list'),
    path('address/add/',             views.add_address,      name='add_address'),
    path('bill/',                    views.bill,             name='bill'),
    path('bill/<int:address_id>/',   views.bill,             name='bill_with_address'),
    path('thank-you/',               views.thank_you,        name='thank_you'),
    path('orders/',                  views.orders,           name='orders'),

    # Authenticated – Features
    path('bmi/',                     views.bmi,              name='bmi'),
    path('feedback/',                views.feedback,         name='feedback'),
]
