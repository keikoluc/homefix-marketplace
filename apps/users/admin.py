from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Seller, User


@admin.register(User)
class HomeFixUserAdmin(UserAdmin):
    model = User
    list_display = ("email", "role", "is_staff", "is_verified", "created_at")
    ordering = ("-created_at",)
    list_filter = ("role", "is_staff", "is_verified")
    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "phone", "avatar")}),
        (
            "Address",
            {"fields": ("region", "district", "address", "latitude", "longitude")},
        ),
        ("Permissions", {"fields": ("role", "is_active", "is_staff", "is_superuser")}),
        ("Verification", {"fields": ("is_verified", "verified_via", "preferred_language")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": ("email", "password1", "password2", "role"),
            },
        ),
    )
    search_fields = ("email", "first_name", "last_name", "phone")


@admin.register(Seller)
class SellerAdmin(admin.ModelAdmin):
    list_display = ("business_name", "email", "phone", "rating", "delivery_available")
    search_fields = ("business_name", "email", "phone")
