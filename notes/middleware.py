from django.http import JsonResponse


def health_check(get_response):
    """Answer GET /health directly, for the platform's health checks."""

    def middleware(request):
        if request.path == "/health":
            return JsonResponse({"status": "ok"})
        return get_response(request)

    return middleware
