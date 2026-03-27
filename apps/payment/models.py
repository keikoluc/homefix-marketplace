from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from apps.order.models import Order


class Payment(models.Model):
    class Method(models.TextChoices):
        CASH = "cash", _("Cash")
        CLICK = "click", _("Click")
        PAYME = "payme", _("Payme")
        STRIPE = "stripe", _("Stripe")

    class Status(models.TextChoices):
        PENDING = "pending", _("Pending")
        PAID = "paid", _("Paid")
        FAILED = "failed", _("Failed")
        REFUNDED = "refunded", _("Refunded")

    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="payment")
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    method = models.CharField(max_length=20, choices=Method.choices, default=Method.CASH)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    transaction_id = models.CharField(max_length=100, blank=True)
    paid_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def mark_paid(self, transaction_id=""):
        self.status = self.Status.PAID
        self.transaction_id = transaction_id
        self.paid_at = timezone.now()
        self.save(update_fields=["status", "transaction_id", "paid_at"])

    def __str__(self):
        return f"Payment for order #{self.order_id}"
