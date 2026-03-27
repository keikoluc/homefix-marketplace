from django.urls import path

from .views import HomeFixTokenObtainPairView, HomeFixTokenRefreshView, MeView, RegisterView


urlpatterns = [
    path("register/", RegisterView.as_view(), name="auth-register"),
    path("login/", HomeFixTokenObtainPairView.as_view(), name="token-obtain-pair"),
    path("refresh/", HomeFixTokenRefreshView.as_view(), name="token-refresh"),
    path("me/", MeView.as_view(), name="auth-me"),
]
