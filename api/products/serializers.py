from rest_framework import serializers

from apps.products.models import Category, Product, ProductAsset


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "icon"]


class ProductAssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductAsset
        fields = ["id", "asset_type", "file_url", "thumbnail_url"]


class ProductSerializer(serializers.ModelSerializer):
    assets = ProductAssetSerializer(many=True, read_only=True)
    seller_name = serializers.CharField(source="seller.business_name", read_only=True)
    category_name = serializers.CharField(source="category.name", read_only=True)
    discounted_price = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        read_only=True,
    )

    class Meta:
        model = Product
        fields = [
            "id",
            "seller",
            "seller_name",
            "category",
            "category_name",
            "name",
            "slug",
            "description",
            "brand",
            "unit",
            "price",
            "stock_qty",
            "discount_percent",
            "discounted_price",
            "status",
            "image",
            "is_featured",
            "assets",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["seller", "created_at", "updated_at"]
