"""
admin.py – Energym Fitness Club Management System
Replaces a separate PHP admin panel with Django's built-in admin.
All CRUD that was done via PHP admin pages (add packages, categories,
manage users, view orders, feedbacks) is now handled here.
"""

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User

from .models import UserProfile, Category, Package, CartItem, Address, Feedback

# ---- Inline UserProfile inside User admin ----
class UserProfileInline(admin.StackedInline):
    model         = UserProfile
    can_delete    = False
    verbose_name_plural = 'Profile'
    fk_name       = 'user'

class UserAdmin(BaseUserAdmin):
    inlines = (UserProfileInline,)

admin.site.unregister(User)
admin.site.register(User, UserAdmin)


# ---- Category ----
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display  = ('id', 'name')
    search_fields = ('name',)


# ---- Package ----
@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display  = ('id', 'name', 'category', 'price', 'discount_price', 'months')
    list_filter   = ('category',)
    search_fields = ('name', 'description')


# ---- CartItem ----
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display  = ('id', 'user', 'package', 'quantity', 'paid', 'date_added')
    list_filter   = ('paid', 'status')
    search_fields = ('user__email', 'package__name')
    date_hierarchy = 'date_added'


# ---- Address ----
@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display  = ('id', 'user', 'address')
    search_fields = ('user__email', 'address')


# ---- Feedback ----
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display  = ('id', 'user', 'created_at', 'feedback')
    search_fields = ('user__email', 'feedback')
    date_hierarchy = 'created_at'


# ---- Site branding ----
admin.site.site_header  = 'Energym Admin'
admin.site.site_title   = 'Energym'
admin.site.index_title  = 'Fitness Club Management'
