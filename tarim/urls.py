from django.urls import path
from . import views

urlpatterns = [
    path("", views.ekim_listesi, name="ekim_listesi"),
]