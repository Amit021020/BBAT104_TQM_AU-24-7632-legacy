from django.urls import path

from .views import (
    MediCareLoginView,
    MediCareLogoutView
)

app_name = "accounts"

urlpatterns = [
    path(
        "login/",
        MediCareLoginView.as_view(),
        name="login"
    ),
    path(
        "logout/",
        MediCareLogoutView.as_view(),
        name="logout"
    ),
]