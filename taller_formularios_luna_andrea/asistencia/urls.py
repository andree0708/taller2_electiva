from django.urls import path
from . import views

app_name = "asistencia"

urlpatterns = [
    path("", views.asistencia_index, name="index"),
    path("nuevo/", views.asistencia_create, name="nuevo"),
    path("success/", views.asistencia_success, name="success"),
]
