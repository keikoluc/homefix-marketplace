from django.utils.deprecation import MiddlewareMixin
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

class RequestLogMiddleware(MiddlewareMixin):
    """Har bir requestni log qiladi"""
    def process_request(self, request):
        user = request.user if request.user.is_authenticated else "Anonymous"
        method = request.method
        path = request.path
        logger.info(f"[{timezone.now()}] {user} {method} {path}")
        return None


from django.utils import translation

class UserLanguageMiddleware:
    """Foydalanuvchining tilini sozlaydi (Accept-Language yoki profil orqali)"""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        lang = request.headers.get('Accept-Language') or 'uz'
        translation.activate(lang)
        response = self.get_response(request)
        translation.deactivate()
        return response



import uuid

class RequestIDMiddleware:
    """Har bir requestga unikal ID biriktiradi (debug va log uchun)"""
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.id = str(uuid.uuid4())
        response = self.get_response(request)
        response["X-Request-ID"] = request.id
        return response
