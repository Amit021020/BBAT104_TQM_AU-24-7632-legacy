from django.urls import path

from . import views


app_name = "doctors"

urlpatterns = [

    path(
        "",
        views.doctor_list,
        name="list"
    ),

    path(
        "schedules/",
        views.schedule_list,
        name="schedules"
    ),

    path(
        "schedules/create/",
        views.schedule_create,
        name="schedule_create"
    ),
]