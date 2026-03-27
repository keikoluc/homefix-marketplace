from rest_framework import serializers

from apps.payment.models import Payment


class PaymentSerializer(serializers.ModelSerializer):
    order_number = serializers.IntegerField(source="order.id", read_only=True)

    class Meta:
        model = Payment
        fields = [
            "id",
            "order",
            "order_number",
            "amount",
            "method",
            "status",
            "transaction_id",
            "paid_at",
            "created_at",
        ]
        read_only_fields = ["paid_at", "created_at"]
