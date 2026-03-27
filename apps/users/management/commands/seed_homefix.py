from django.core.management.base import BaseCommand
from django.utils.text import slugify

from apps.carrier.models import Carrier
from apps.products.models import Category, Product
from apps.users.models import Seller, User


class Command(BaseCommand):
    help = "Create demo data for HomeFix"

    def handle(self, *args, **options):
        seller_user, _ = User.objects.get_or_create(
            email="seller@homefix.uz",
            defaults={
                "first_name": "Home",
                "last_name": "Seller",
                "role": User.Role.SELLER,
                "phone": "+998901112233",
            },
        )
        seller_user.set_password("Seller123!")
        seller_user.save()

        seller, _ = Seller.objects.get_or_create(
            user=seller_user,
            defaults={
                "business_name": "HomeFix Premium Store",
                "business_address": "Tashkent city",
                "phone": "+998901112233",
                "email": "seller@homefix.uz",
                "description": "Finishing materials and repair supplies",
                "delivery_available": True,
            },
        )

        for name in ["Paint", "Flooring", "Lighting", "Doors"]:
            Category.objects.get_or_create(name=name, slug=slugify(name))

        for item in [
            ("Premium White Paint", "paint", 180000, "bucket"),
            ("Laminate 32 Class", "flooring", 145000, "m2"),
            ("Smart LED Lamp", "lighting", 95000, "piece"),
        ]:
            category = Category.objects.get(slug=item[1])
            Product.objects.get_or_create(
                slug=slugify(item[0]),
                defaults={
                    "seller": seller,
                    "category": category,
                    "name": item[0],
                    "description": f"{item[0]} for modern homes",
                    "unit": item[3],
                    "price": item[2],
                    "stock_qty": 50,
                    "status": Product.Status.ACTIVE,
                    "is_featured": True,
                },
            )

        Carrier.objects.get_or_create(
            name="Fast Cargo",
            defaults={
                "phone": "+998909998877",
                "vehicle_type": "Labo",
                "capacity_kg": 800,
                "price_per_km": 8000,
                "service_area": "Tashkent",
                "available": True,
            },
        )

        self.stdout.write(self.style.SUCCESS("Demo data created."))
