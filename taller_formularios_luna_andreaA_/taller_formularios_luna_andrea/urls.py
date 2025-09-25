from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('asistencia/', include('asistencia.urls')),  # <--- aquí enlazamos la app asistencia
    # Si quieres que el formulario quede en la raíz (127.0.0.1:8000/), usa en su lugar:
    # path('', include('asistencia.urls')),
]
