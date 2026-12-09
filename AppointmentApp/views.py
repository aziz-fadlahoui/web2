from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView, DetailView, ListView

from AccountApp.models import Patient

from .forms import AppointmentForm
from .models import Appointment


def rdv_par_statut(request, status):
    status_map = {
        "en-attente": Appointment.Status.PENDING,
        "confirme": Appointment.Status.CONFIRMED,
        "annule": Appointment.Status.CANCELLED,
    }
    appointments = Appointment.objects.filter(status=status_map[status])
    return render(
        request,
        "AppointmentApp/rdv_par_statut.html",
        {"appointments": appointments, "status": status},
    )


def DetailRdv(request, patient_id, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id, patient_id=patient_id)
    return render(request, "AppointmentApp/detail_rdv.html", {"rdv": rdv})


class ListRdv(ListView):
    model = Appointment
    template_name = "AppointmentApp/list_rdv.html"
    context_object_name = "appointments"


class DetailRdvView(DetailView):
    model = Appointment
    template_name = "AppointmentApp/detail_rdv.html"
    context_object_name = "rdv"


class PrendreRdv(CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = "AppointmentApp/prendre_rdv.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["patient"] = get_object_or_404(Patient, pk=self.kwargs["patient_id"])
        return context

    def form_valid(self, form):
        patient = get_object_or_404(Patient, pk=self.kwargs["patient_id"])
        form.instance.patient = patient
        form.instance.status = Appointment.Status.PENDING
        return super().form_valid(form)
