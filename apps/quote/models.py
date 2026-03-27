from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.products.models import Product
from apps.users.models import Seller, User


class Quote(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", _("Pending")
        REVIEWING = "reviewing", _("Reviewing")
        ACCEPTED = "accepted", _("Accepted")
        REJECTED = "rejected", _("Rejected")

    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="quotes")
    material = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=255)
    area = models.FloatField(help_text="m2")
    address = models.TextField()
    details = models.TextField(blank=True)
    preferred_companies = models.ManyToManyField(Seller, blank=True, related_name="quotes")
    estimated_price = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Quote #{self.pk} - {self.title}"
