from rest_framework import serializers
from apps.order.models import Order, OrderItem
from products.products_serializers import ProductSerializer
from users.user_serializer import UserSerializer,SellerSerializer

class OrderItemSerializer(serializers.ModelSerializer):
    """Buyurtmadagi mahsulotlar"""
    product = serializers.PrimaryKeyRelatedField(queryset=ProductSerializer.Meta.model.objects.all())
    total = serializers.ReadOnlyField()

    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'quantity', 'price', 'total']


class OrderSerializer(serializers.ModelSerializer):
    """Buyurtmalar"""
    customer = serializers.PrimaryKeyRelatedField(queryset=UserSerializer.Meta.model.objects.all())
    seller = serializers.PrimaryKeyRelatedField(queryset=SellerSerializer.Meta.model.objects.all())
    # carrier = serializers.PrimaryKeyRelatedField(queryset=CarrierSerializer.Meta.model.objects.all(), required=False, allow_null=True)
    items = OrderItemSerializer(many=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'customer',
            'seller',
            'carrier',
            'delivery_type',
            'address',
            'total_price',
            'status',
            'created_at',
            'items',
        ]
        read_only_fields = ['total_price', 'created_at', 'status']

    def create(self, validated_data):
        items_data = validated_data.pop('items')
        # Buyurtma yaratish
        order = Order.objects.create(**validated_data)
        
        total_price = 0
        for item_data in items_data:
            product = item_data['product']
            quantity = item_data.get('quantity', 1)
            price = item_data.get('price', product.price)
            OrderItem.objects.create(order=order, product=product, quantity=quantity, price=price)
            total_price += price * quantity

        # Total price yangilash
        order.total_price = total_price
        order.save()
        return order

    def update(self, instance, validated_data):
        items_data = validated_data.pop('items', None)

        # Order ma'lumotlarini yangilash
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        if items_data is not None:
            # Eski itemlarni o‘chirib, yangi itemlar qo‘shish
            instance.items.all().delete()
            total_price = 0
            for item_data in items_data:
                product = item_data['product']
                quantity = item_data.get('quantity', 1)
                price = item_data.get('price', product.price)
                OrderItem.objects.create(order=instance, product=product, quantity=quantity, price=price)
                total_price += price * quantity
            instance.total_price = total_price
            instance.save()

        return instance
