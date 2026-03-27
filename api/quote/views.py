from rest_framework import permissions, viewsets

from apps.quote.models import Quote

from .serializers import QuoteSerializer


class QuoteViewSet(viewsets.ModelViewSet):
    serializer_class = QuoteSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["status", "material"]
    search_fields = ["title", "address", "details"]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Quote.objects.select_related("customer", "material").prefetch_related(
                "preferred_companies"
            )
        return (
            Quote.objects.filter(customer=user)
            .select_related("customer", "material")
            .prefetch_related("preferred_companies")
        )

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
