from django.urls import path
from . import views


urlpatterns = [
    path("nuevo/", views.crear_solicitud, name="solicitudes_new"),
    path("success/", views.solicitud_success, name="solicitudes_success"),
]


