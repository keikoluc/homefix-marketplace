# import random
# import string
# from django.utils import timezone
# from django.core.mail import send_mail
# from django.conf import settings


# def generate_code(length=6):
#     """Tasdiqlash kodi (email yoki Telegram uchun)"""
#     return ''.join(random.choices(string.digits, k=length))


# def send_verification_email(email, code):
#     """Foydalanuvchiga email orqali tasdiqlash kodi yuboradi"""
#     subject = "HomeFix — Tasdiqlash kodi"
#     message = f"Sizning tasdiqlash kodingiz: {code}\n\nHomeFix jamoasi."
#     send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])


# def calculate_discounted_price(price, discount_percent):
#     """Chegirmali narxni hisoblaydi"""
#     if discount_percent and discount_percent > 0:
#         return price - (price * discount_percent / 100)
#     return price


# def current_time():
#     """Serverning joriy vaqtini qaytaradi"""
#     return timezone.now()


# def generate_filename(instance, filename):
#     """Faylga unikal nom biriktirish uchun (media yuklashda)"""
#     ext = filename.split('.')[-1]
#     return f"{instance.__class__.__name__.lower()}_{instance.pk or 'new'}.{ext}"
# # 📦 Mahsulot holatlari
# PRODUCT_STATUS = [
#     ('active', 'Active'),
#     ('inactive', 'Inactive'),
#     ('out_of_stock', 'Out of Stock'),
# ]

# # 💸 To‘lov turlari
# PAYMENT_METHODS = [
#     ('cash', 'Naqt'),
#     ('click', 'Click'),
#     ('payme', 'Payme'),
#     ('stripe', 'Stripe'),
# ]

# # 🚚 Yetkazib berish turlari
# DELIVERY_TYPES = [
#     ('pickup', 'Pick Up'),
#     ('delivery', 'Delivery'),
#     ('carrier', 'Carrier'),
# ]

# # 🏗️ Buyurtma statuslari
# ORDER_STATUS = [
#     ('pending', 'Pending'),
#     ('accepted', 'Accepted'),
#     ('in_progress', 'In Progress'),
#     ('out_for_delivery', 'Out for Delivery'),
#     ('delivered', 'Delivered'),
#     ('cancelled', 'Cancelled'),
# ]

# # 🌍 Tillar
# LANGUAGES = [
#     ('uz', 'Uzbek'),
#     ('en', 'English'),
#     ('ru', 'Russian'),
# ]

# # 📊 Default parametrlar
# DEFAULT_PAGE_SIZE = 20
# MAX_UPLOAD_SIZE_MB = 10
