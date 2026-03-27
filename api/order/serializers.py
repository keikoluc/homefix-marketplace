from django.db import transaction
from rest_framework import serializers

from apps.order.models import Order, OrderItem
from apps.products.models import Product


class OrderItemCreateSerializer(serializers.Serializer):
    product = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all())
    quantity = serializers.IntegerField(min_value=1)


class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name", read_only=True)
    total = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ["id", "product", "product_name", "quantity", "price", "total"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    customer_email = serializers.CharField(source="customer.email", read_only=True)
    seller_name = serializers.CharField(source="seller.business_name", read_only=True)

    class Meta:
        model = Order
        fields = [
            "id",
            "customer",
            "customer_email",
            "seller",
            "seller_name",
            "carrier",
            "delivery_type",
            "address",
            "notes",
            "subtotal",
            "delivery_fee",
            "total_price",
            "status",
            "items",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "customer",
            "subtotal",
            "total_price",
            "created_at",
            "updated_at",
        ]


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemCreateSerializer(many=True)

    class Meta:
        model = Order
        fields = [
            "seller",
            "carrier",
            "delivery_type",
            "address",
            "notes",
            "delivery_fee",
            "items",
        ]

    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("At least one product is required.")
        return value

    @transaction.atomic
    def create(self, validated_data):
        items_data = validated_data.pop("items")
        order = Order.objects.create(customer=self.context["request"].user, **validated_data)
        subtotal = 0
        for item_data in items_data:
            product = item_data["product"]
            quantity = item_data["quantity"]
            if product.stock_qty < quantity:
                raise serializers.ValidationError(
                    {"items": f"{product.name} does not have enough stock."}
                )
            price = product.discounted_price
            OrderItem.objects.create(order=order, product=product, quantity=quantity, price=price)
            product.stock_qty -= quantity
            product.save(update_fields=["stock_qty"])
            subtotal += price * quantity
        order.subtotal = subtotal
        order.total_price = subtotal + order.delivery_fee
        order.save(update_fields=["subtotal", "total_price"])
        return order
