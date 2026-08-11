from django.urls import path
from .views import landing, home, login_view

urlpatterns = [
    path("", landing, name="landing"),
    path("home/", home, name="home"),
    path("login/", login_view, name="login"),
]