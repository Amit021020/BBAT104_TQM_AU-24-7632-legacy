from django.urls import path

from . import views

app_name = "appointments"

urlpatterns = [
    path("", views.appointment_list, name="list"),
    path("book/", views.appointment_create, name="create"),
    path(
        "<int:pk>/status/",
        views.appointment_status,
        name="status"
    ),
]