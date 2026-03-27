from django.urls import include, path


urlpatterns = [
    path("auth/", include("api.users.urls")),
    path("products/", include("api.products.urls")),
    path("quotes/", include("api.quote.urls")),
    path("orders/", include("api.order.urls")),
    path("payments/", include("api.payment.urls")),
    path("carriers/", include("api.carrier.urls")),
]
