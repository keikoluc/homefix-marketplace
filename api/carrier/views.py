from rest_framework import permissions, viewsets

from apps.carrier.models import Carrier

from .serializers import CarrierSerializer


class CarrierViewSet(viewsets.ModelViewSet):
    queryset = Carrier.objects.all()
    serializer_class = CarrierSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    filterset_fields = ["available", "vehicle_type"]
    search_fields = ["name", "service_area", "vehicle_type"]
