from django.db import models

from apps.products.models import Product
from apps.users.models import User


class PreviewAsset(models.Model):
    ASSET_TYPE = [
        ("2d", "2D Texture"),
        ("3d", "3D Model"),
        ("ar", "AR File"),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="previews")
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    asset_type = models.CharField(max_length=10, choices=ASSET_TYPE)
    file = models.FileField(upload_to="previews/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} ({self.asset_type})"
