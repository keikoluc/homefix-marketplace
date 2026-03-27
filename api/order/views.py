from rest_framework import permissions, viewsets

from apps.order.models import Order

from .serializers import OrderCreateSerializer, OrderSerializer


class OrderViewSet(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["status", "delivery_type", "seller"]
    ordering_fields = ["created_at", "total_price"]

    def get_queryset(self):
        queryset = Order.objects.select_related(
            "customer",
            "seller",
            "carrier",
        ).prefetch_related("items__product")
        user = self.request.user
        if user.is_staff:
            return queryset
        if hasattr(user, "seller_profile"):
            return queryset.filter(seller=user.seller_profile)
        return queryset.filter(customer=user)

    def get_serializer_class(self):
        if self.action == "create":
            return OrderCreateSerializer
        return OrderSerializer
