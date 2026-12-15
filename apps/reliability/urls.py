from django.urls import path
from . import views

app_name = "reliability"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("backup/", views.backup_database, name="backup"),
]
