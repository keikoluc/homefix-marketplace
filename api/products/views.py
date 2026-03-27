from rest_framework import permissions, viewsets

from apps.products.models import Category, Product
from common.permissions import IsSellerOrReadOnly

from .serializers import CategorySerializer, ProductSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "slug"
    search_fields = ["name", "slug"]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("seller", "category").prefetch_related("assets")
    serializer_class = ProductSerializer
    permission_classes = [IsSellerOrReadOnly]
    lookup_field = "slug"
    filterset_fields = ["category__slug", "status", "seller__id", "is_featured"]
    search_fields = ["name", "description", "brand"]
    ordering_fields = ["price", "created_at"]

    def perform_create(self, serializer):
        serializer.save(seller=self.request.user.seller_profile)
