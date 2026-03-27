from django.contrib.auth import get_user_model
from django.db import transaction
from rest_framework import serializers

from apps.users.models import Seller


User = get_user_model()


class SellerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Seller
        fields = [
            "id",
            "business_name",
            "business_address",
            "phone",
            "email",
            "description",
            "working_hours",
            "delivery_available",
            "handles_heavy_loads",
            "contract_with_platform",
            "tax_info",
            "rating",
            "portfolio_links",
        ]
        read_only_fields = ["rating"]


class UserSerializer(serializers.ModelSerializer):
    seller_profile = SellerSerializer(read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "phone",
            "role",
            "region",
            "district",
            "address",
            "preferred_language",
            "is_verified",
            "seller_profile",
        ]
        read_only_fields = ["id", "is_verified"]


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    seller_profile = SellerSerializer(required=False)

    class Meta:
        model = User
        fields = [
            "email",
            "password",
            "first_name",
            "last_name",
            "phone",
            "role",
            "region",
            "district",
            "address",
            "preferred_language",
            "seller_profile",
        ]

    def validate(self, attrs):
        role = attrs.get("role", User.Role.CUSTOMER)
        seller_data = attrs.get("seller_profile")
        if role == User.Role.SELLER and not seller_data:
            raise serializers.ValidationError(
                {"seller_profile": "Seller profile is required for seller accounts."}
            )
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        seller_data = validated_data.pop("seller_profile", None)
        role = validated_data.get("role", User.Role.CUSTOMER)
        user = User.objects.create_user(**validated_data)
        if role == User.Role.SELLER:
            Seller.objects.create(user=user, **seller_data)
        return user


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "first_name",
            "last_name",
            "phone",
            "region",
            "district",
            "address",
            "preferred_language",
        ]
