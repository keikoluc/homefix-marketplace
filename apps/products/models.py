from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.users.models import Seller


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=80, blank=True)

    class Meta:
        verbose_name_plural = "categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):
    class Status(models.TextChoices):
        ACTIVE = "active", _("Active")
        DRAFT = "draft", _("Draft")
        OUT_OF_STOCK = "out_of_stock", _("Out of stock")

    seller = models.ForeignKey(Seller, on_delete=models.CASCADE, related_name="products")
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="products",
    )
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    brand = models.CharField(max_length=100, blank=True)
    unit = models.CharField(max_length=20, help_text="m2, dona, kg")
    price = models.DecimalField(max_digits=12, decimal_places=2)
    stock_qty = models.PositiveIntegerField(default=0)
    discount_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ACTIVE)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    @property
    def discounted_price(self):
        if self.discount_percent > 0:
            return self.price - (self.price * self.discount_percent / 100)
        return self.price

    def __str__(self):
        return self.name


class ProductAsset(models.Model):
    class AssetType(models.TextChoices):
        IMAGE_2D = "2d", _("2D texture")
        MODEL_3D = "3d", _("3D model")
        AR = "ar", _("AR model")

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="assets")
    asset_type = models.CharField(max_length=10, choices=AssetType.choices)
    file_url = models.URLField()
    thumbnail_url = models.URLField(blank=True)

    def __str__(self):
        return f"{self.product.name} - {self.asset_type}"
