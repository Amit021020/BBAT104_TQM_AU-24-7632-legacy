from django.urls import path
from . import views

app_name = "encounters"

urlpatterns = [
    path(
        "<int:pk>/consult/",
        views.consultation,
        name="consultation"
    ),
    path(
        "<int:pk>/history/",
        views.patient_history,
        name="history"
    ),
]
