from django import forms
from .models import Asistencia

class AsistenciaForm(forms.ModelForm):
    class Meta:
        model = Asistencia
        fields = [
            "nombre_completo",
            "documento_identidad",
            "correo_electronico",
            "fecha_asistencia",
            "hora_ingreso",
            "hora_salida",
            "presente",
            "observaciones",
        ]
        widgets = {
            "correo_electronico": forms.EmailInput(attrs={"type": "email", "placeholder": "nombre@dominio.com"}),
            "fecha_asistencia": forms.DateInput(attrs={"type": "date"}),
            "hora_ingreso": forms.TimeInput(attrs={"type": "time"}),
            "hora_salida": forms.TimeInput(attrs={"type": "time"}),
            "observaciones": forms.Textarea(attrs={"rows": 4}),
        }
        error_messages = {
            "correo_electronico": {
                "invalid": "Ingresa un correo electrónico válido (ej: nombre@dominio.com).",
                "required": "El correo electrónico es obligatorio.",
            }
        }
