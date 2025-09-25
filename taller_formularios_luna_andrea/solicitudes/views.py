from django.shortcuts import render, redirect
from .forms import SolicitudForm


def crear_solicitud(request):
    if request.method == "POST":
        form = SolicitudForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("solicitudes_success")
    else:
        form = SolicitudForm()
    return render(request, "solicitudes/solicitud_form.html", {"form": form})


def solicitud_success(request):
    return render(request, "solicitudes/success.html")
