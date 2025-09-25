from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import AsistenciaForm

def asistencia_index(request):
    return render(request, "asistencia/index.html")

def asistencia_create(request):
    if request.method == "POST":
        form = AsistenciaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Guardado exitosamente.")
            return redirect("asistencia:success")
    else:
        form = AsistenciaForm()
    return render(request, "asistencia/asistencia_form.html", {"form": form})

def asistencia_success(request):
    return render(request, "asistencia/asistencia_success.html")
