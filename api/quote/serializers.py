from rest_framework import serializers

from apps.quote.models import Quote


class QuoteSerializer(serializers.ModelSerializer):
    customer_email = serializers.CharField(source="customer.email", read_only=True)
    preferred_companies_count = serializers.IntegerField(
        source="preferred_companies.count",
        read_only=True,
    )

    class Meta:
        model = Quote
        fields = [
            "id",
            "customer",
            "customer_email",
            "material",
            "title",
            "area",
            "address",
            "details",
            "preferred_companies",
            "preferred_companies_count",
            "estimated_price",
            "status",
            "created_at",
        ]
        read_only_fields = ["customer", "estimated_price", "created_at"]
