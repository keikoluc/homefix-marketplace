from rest_framework import serializers

from apps.carrier.models import Carrier


class CarrierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Carrier
        fields = [
            "id",
            "name",
            "phone",
            "vehicle_type",
            "capacity_kg",
            "price_per_km",
            "service_area",
            "available",
            "rating",
        ]
