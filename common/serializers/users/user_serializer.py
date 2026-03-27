from rest_framework import serializers
from django.contrib.auth import get_user_model
from apps.users.models import Seller

User = get_user_model()


# 🔹 1️⃣ Oddiy foydalanuvchi uchun serializer
class UserSerializer(serializers.ModelSerializer):
    """Foydalanuvchi profilini ko‘rish va yangilash uchun"""
    class Meta:
        model = User
        fields = [
            "id", "username", "email", "phone", "is_verified", "verified_via",
            "region", "district", "address", "latitude", "longitude", "avatar"
        ]
        read_only_fields = ["is_verified", "verified_via"]


# 🔹 2️⃣ Register (ro‘yxatdan o‘tish) uchun serializer
class RegisterSerializer(serializers.ModelSerializer):
    """Yangi foydalanuvchini ro‘yxatdan o‘tkazish"""
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Bu email bilan foydalanuvchi allaqachon mavjud.")
        return value

    def create(self, validated_data):
        """Yangi foydalanuvchi yaratish"""
        user = User.objects.create_user(
            email=validated_data["email"],
            username=validated_data["username"],
            password=validated_data["password"],
        )
        return user


# 🔹 3️⃣ Parolni o‘zgartirish uchun serializer
class ChangePasswordSerializer(serializers.Serializer):
    """Foydalanuvchi parolini o‘zgartirish"""
    old_password = serializers.CharField(write_only=True)
    new_password = serializers.CharField(write_only=True, min_length=6)

    def validate_old_password(self, value):
        user = self.context["request"].user
        if not user.check_password(value):
            raise serializers.ValidationError("Eski parol noto‘g‘ri.")
        return value

    def save(self, **kwargs):
        user = self.context["request"].user
        user.set_password(self.validated_data["new_password"])
        user.save()
        return user


# 🔹 4️⃣ Seller (biznes) uchun serializer
class SellerSerializer(serializers.ModelSerializer):
    """Sotuvchi profili uchun serializer"""
    user = UserSerializer(read_only=True)

    class Meta:
        model = Seller
        fields = [
            "id", "user", "business_name", "business_address",
            "phone", "email", "extra_office_phone", "working_hours",
            "delivery_available", "handles_heavy_loads", "contract_with_platform",
            "tax_info", "rating", "portfolio_links",
        ]
        read_only_fields = ["rating"]

    def create(self, validated_data):
        """Yangi seller profil yaratish"""
        request = self.context.get("request")
        user = request.user if request else None
        if not user or not user.is_authenticated:
            raise serializers.ValidationError("Foydalanuvchi autentifikatsiyadan o‘tmagan.")
        seller = Seller.objects.create(user=user, **validated_data)
        return seller
