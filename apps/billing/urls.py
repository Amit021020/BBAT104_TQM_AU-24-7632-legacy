from django.urls import path
from . import views

app_name = "billing"

urlpatterns = [
    path("", views.bill_list, name="list"),
    path("<int:pk>/pay/", views.pay_bill, name="pay"),
]
