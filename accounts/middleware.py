import logging
import time

from django.conf import settings
from django.http import JsonResponse


logger = logging.getLogger("request_logger")


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        ip_address = self.get_client_ip(request)

        response = self.get_response(request)

        request_time = time.time() - start_time

        logger.info(
            "IP: %s | Method: %s | Path: %s | Request Time: %.4f seconds",
            ip_address,
            request.method,
            request.path,
            request_time,
        )

        return response

    @staticmethod
    def get_client_ip(request):
        forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")

        if forwarded_for:
            return forwarded_for.split(",")[0].strip()

        return request.META.get("REMOTE_ADDR", "unknown")


class RateLimitMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response
        self.requests = {}

    def __call__(self, request):

        if request.path == "/home/":

            identifier = self.get_identifier(request)
            limit = self.get_limit(request)
            current_time = time.time()

            request_times = self.requests.get(identifier, [])

            request_times = [
                request_time
                for request_time in request_times
                if current_time - request_time
                < settings.RATE_LIMIT_WINDOW
            ]

            if len(request_times) >= limit:
                return JsonResponse(
                    {
                        "error": "Rate limit exceeded",
                        "message": (
                            f"Maximum {limit} request(s) "
                            "allowed per minute."
                        ),
                    },
                    status=429,
                )

            request_times.append(current_time)
            self.requests[identifier] = request_times

        return self.get_response(request)

    def get_identifier(self, request):

        if request.user.is_authenticated:
            return f"user:{request.user.id}"

        ip_address = request.META.get(
            "REMOTE_ADDR",
            "unknown",
        )

        return f"ip:{ip_address}"

    def get_limit(self, request):

        if not request.user.is_authenticated:
            return settings.RATE_LIMITS["unauthenticated"]

        try:
            loyalty = request.user.profile.loyalty
        except AttributeError:
            return settings.RATE_LIMITS["unauthenticated"]

        return settings.RATE_LIMITS.get(
            loyalty,
            settings.RATE_LIMITS["unauthenticated"],
        )