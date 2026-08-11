import json

from django.contrib.auth import authenticate, login
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


def landing(request):
    return JsonResponse({
        "message": "Welcome to Middleware Project",
        "home": "/home/"
    })


def home(request):
    return JsonResponse({
        "message": "Welcome to Home Page",
        "user": request.user.email if request.user.is_authenticated else "Anonymous"
    })


@csrf_exempt
def login_view(request):
    if request.method != "POST":
        return JsonResponse(
            {"error": "Only POST method is allowed"},
            status=405
        )

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse(
            {"error": "Invalid JSON"},
            status=400
        )

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return JsonResponse(
            {"error": "Email and password are required"},
            status=400
        )

    user = authenticate(
        request,
        username=email,
        password=password
    )

    if user is None:
        return JsonResponse(
            {"error": "Invalid email or password"},
            status=401
        )

    login(request, user)

    return JsonResponse({
        "message": "Login successful",
        "email": user.email,
        "user_id": user.id
    })