"""
views.py – Energym Fitness Club Management System

PHP file  →  Django view
---------    -------------------
index.php         → home
register.php      → register
questions.php     → (merged into register)
login.php         → user_login
logout.php        → user_logout
welcome.php       → welcome  (products listing)
viewdetails.php   → view_details
viewcart.php      → view_cart
delete.php        → delete_cart_item
address.php       → address_list
addaddress.php    → add_address
bill.php          → bill
thankyou.php      → thank_you
orders.php        → orders
bmi.php           → bmi
feedback.php      → feedback
"""

from decimal import Decimal

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages

from .models import Category, Package, CartItem, Address, Feedback, UserProfile
from .forms  import RegistrationForm, LoginForm, AddressForm, FeedbackForm, BMIForm


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _cart_count(user):
    """Return the number of unpaid cart items for a logged-in user."""
    if user.is_authenticated:
        return CartItem.objects.filter(user=user, paid=False).count()
    return 0


# ---------------------------------------------------------------------------
# Home  ←  index.php
# ---------------------------------------------------------------------------
def home(request):
    return render(request, 'gym/index.html', {'cart_count': _cart_count(request.user)})


# ---------------------------------------------------------------------------
# Register  ←  register.php / questions.php
# ---------------------------------------------------------------------------
def register(request):
    if request.user.is_authenticated:
        return redirect('welcome')

    form = RegistrationForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        cd = form.cleaned_data
        # Create Django User
        user = User.objects.create_user(
            username   = cd['email'],          # use email as username (unique)
            email      = cd['email'],
            password   = cd['password'],
            first_name = cd['first_name'],
            last_name  = cd['last_name'],
        )
        # Create UserProfile with extra gym fields
        UserProfile.objects.create(
            user     = user,
            gender   = cd['gender'],
            phone    = cd['phone'],
            pfitness = cd['pfitness'],
            typefood = cd['typefood'],
            rate     = cd['rate'],
            height   = cd['height'],
            weight   = cd['weight'],
        )
        messages.success(request, 'Registration successful! Please log in.')
        return redirect('login')

    return render(request, 'gym/register.html', {'form': form, 'cart_count': 0})


# ---------------------------------------------------------------------------
# Login  ←  login.php
# ---------------------------------------------------------------------------
def user_login(request):
    if request.user.is_authenticated:
        return redirect('welcome')

    if request.method == 'POST':
        email    = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()
        # Django username == email
        user = authenticate(request, username=email, password=password)
        if user:
            login(request, user)
            return redirect('welcome')
        else:
            messages.error(request, 'Invalid email or password.')

    return render(request, 'gym/login.html', {'cart_count': 0})


# ---------------------------------------------------------------------------
# Logout  ←  logout.php
# ---------------------------------------------------------------------------
@login_required
def user_logout(request):
    logout(request)
    return redirect('login')


# ---------------------------------------------------------------------------
# Products / Welcome  ←  welcome.php
# ---------------------------------------------------------------------------
@login_required
def welcome(request):
    categories = Category.objects.all()
    packages   = Package.objects.all()

    # Category filter  ←  btnsearchbycat
    cat_id = request.GET.get('category')
    if cat_id:
        packages = packages.filter(category_id=cat_id)

    # Name search  ←  btnsearch
    search = request.GET.get('search', '').strip()
    if search:
        packages = packages.filter(name__icontains=search)

    return render(request, 'gym/welcome.html', {
        'packages':   packages,
        'categories': categories,
        'search':     search,
        'cat_id':     cat_id,
        'cart_count': _cart_count(request.user),
    })


# ---------------------------------------------------------------------------
# View Details  ←  viewdetails.php
# ---------------------------------------------------------------------------
@login_required
def view_details(request, pk):
    package = get_object_or_404(Package, pk=pk)

    if request.method == 'POST':
        CartItem.objects.create(user=request.user, package=package)
        messages.success(request, f'"{package.name}" added to cart.')
        return redirect('view_cart')

    return render(request, 'gym/viewdetails.html', {
        'package':    package,
        'cart_count': _cart_count(request.user),
    })


# ---------------------------------------------------------------------------
# View Cart  ←  viewcart.php
# ---------------------------------------------------------------------------
@login_required
def view_cart(request):
    items = CartItem.objects.filter(user=request.user, paid=False).select_related('package')
    total = sum(item.get_total() for item in items)

    return render(request, 'gym/viewcart.html', {
        'items':      items,
        'total':      total,
        'cart_count': items.count(),
    })


# ---------------------------------------------------------------------------
# Delete Cart Item  ←  delete.php
# ---------------------------------------------------------------------------
@login_required
def delete_cart_item(request, pk):
    item = get_object_or_404(CartItem, pk=pk, user=request.user)
    item.delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('view_cart')


# ---------------------------------------------------------------------------
# Address List  ←  address.php
# ---------------------------------------------------------------------------
@login_required
def address_list(request):
    addresses = Address.objects.filter(user=request.user)
    return render(request, 'gym/address.html', {
        'addresses': addresses,
        'cart_count': _cart_count(request.user),
    })


# ---------------------------------------------------------------------------
# Add Address  ←  addaddress.php
# ---------------------------------------------------------------------------
@login_required
def add_address(request):
    form = AddressForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        addr      = form.save(commit=False)
        addr.user = request.user
        addr.save()
        messages.success(request, 'Address added successfully.')
        return redirect('address_list')

    return render(request, 'gym/addaddress.html', {
        'form':       form,
        'cart_count': _cart_count(request.user),
    })


# ---------------------------------------------------------------------------
# Bill / Checkout  ←  bill.php
# ---------------------------------------------------------------------------
@login_required
def bill(request, address_id=None):
    # Resolve address – can come from URL param or GET param
    if address_id is None:
        address_id = request.GET.get('id')
    address = get_object_or_404(Address, pk=address_id, user=request.user) if address_id else None

    items = CartItem.objects.filter(user=request.user, paid=False).select_related('package')
    total = sum(item.get_total() for item in items)

    if request.method == 'POST':
        # Mark all unpaid items as paid  ←  UPDATE tblcart SET paid=1
        items.update(paid=True)
        return redirect('thank_you')

    return render(request, 'gym/bill.html', {
        'items':      items,
        'total':      total,
        'address':    address,
        'cart_count': 0,       # cart is being paid
    })


# ---------------------------------------------------------------------------
# Thank You  ←  thankyou.php
# ---------------------------------------------------------------------------
@login_required
def thank_you(request):
    return render(request, 'gym/thankyou.html', {'cart_count': _cart_count(request.user)})


# ---------------------------------------------------------------------------
# My Orders  ←  orders.php
# ---------------------------------------------------------------------------
@login_required
def orders(request):
    items = CartItem.objects.filter(user=request.user, paid=True).select_related('package')
    total = sum(item.get_total() for item in items)

    return render(request, 'gym/orders.html', {
        'items':      items,
        'total':      total,
        'cart_count': _cart_count(request.user),
    })


# ---------------------------------------------------------------------------
# BMI Calculator  ←  bmi.php
# ---------------------------------------------------------------------------
@login_required
def bmi(request):
    result     = None
    bmi_value  = None
    form       = BMIForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        mass   = form.cleaned_data['mass']
        height = form.cleaned_data['height']
        if height > 0:
            bmi_value = round(mass / (height ** 2), 2)
            if bmi_value <= 18.5:
                result = 'UNDERWEIGHT'
            elif bmi_value <= 24.9:
                result = 'NORMAL WEIGHT'
            elif bmi_value <= 29.9:
                result = 'OVERWEIGHT'
            else:
                result = 'OBESE'

    # Fetch diet recommendation from user's profile  ←  SELECT food FROM tbluser
    diet = ''
    try:
        diet = request.user.profile.food or ''
    except UserProfile.DoesNotExist:
        pass

    return render(request, 'gym/bmi.html', {
        'form':       form,
        'result':     result,
        'bmi_value':  bmi_value,
        'diet':       diet,
        'cart_count': _cart_count(request.user),
    })


# ---------------------------------------------------------------------------
# Feedback  ←  feedback.php
# ---------------------------------------------------------------------------
@login_required
def feedback(request):
    form = FeedbackForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        fb      = form.save(commit=False)
        fb.user = request.user
        fb.save()
        messages.success(request, 'Feedback submitted successfully.')
        form = FeedbackForm()   # reset

    return render(request, 'gym/feedback.html', {
        'form':       form,
        'cart_count': _cart_count(request.user),
    })
