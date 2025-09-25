from django.contrib import admin
from .models import Solicitud


@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre_solicitante", "documento", "tipo", "fecha")
    list_filter = ("tipo", "fecha")
    search_fields = ("nombre_solicitante", "documento", "asunto")
