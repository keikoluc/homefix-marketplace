from django.http import JsonResponse


def preview_placeholder(request):
    return JsonResponse({"detail": "Preview endpoint is handled in the API layer."})
