from django.db import models


class Carrier(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    vehicle_type = models.CharField(max_length=100)
    capacity_kg = models.FloatField()
    price_per_km = models.DecimalField(max_digits=10, decimal_places=2)
    service_area = models.CharField(max_length=255, blank=True)
    available = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)

    class Meta:
        ordering = ["-available", "name"]

    def __str__(self):
        return f"{self.name} - {self.vehicle_type}"
