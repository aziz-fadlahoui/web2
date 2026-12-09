from django.contrib.auth.views import LoginView, LogoutView
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from AppointmentApp.forms import AppointmentUpdateForm
from AppointmentApp.models import Appointment

from .models import Doctor, Patient, Specialty


def home(request):
    return render(request, "account/home.html")


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


class PatientLoginView(LoginView):
    template_name = "account/login.html"

    def get_success_url(self):
        if hasattr(self.request.user, "patient"):
            return reverse_lazy("mes_rdv", kwargs={"patient_id": self.request.user.patient.id})
        return reverse_lazy("home")


class PatientLogoutView(LogoutView):
    next_page = reverse_lazy("login")


class ListMedecin(ListView):
    model = Doctor
    template_name = "AccountApp/list_medecin.html"
    context_object_name = "doctors"
    ordering = ["username"]


def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    return render(request, "AccountApp/detail_medecin.html", {"doctor": doctor})


class ListPatient(ListView):
    model = Patient
    template_name = "AccountApp/list_patient.html"
    context_object_name = "patients"
    ordering = ["last_name"]


def MesRdv(request, patient_id):
    patient = get_object_or_404(Patient, pk=patient_id)
    appointments = Appointment.objects.filter(patient=patient).order_by("appointment_date")
    return render(
        request,
        "AccountApp/mes_rdv.html",
        {"patient": patient, "appointments": appointments},
    )


class UpdateRdv(UpdateView):
    model = Appointment
    form_class = AppointmentUpdateForm
    queryset = Appointment.objects.filter(status=Appointment.Status.PENDING)
    template_name = "AccountApp/update_rdv.html"

    def get_success_url(self):
        return reverse_lazy("mes_rdv", kwargs={"patient_id": self.object.patient_id})


def annuler_rdv(request, rdv_id):
    rdv = get_object_or_404(Appointment, pk=rdv_id)
    if request.method == "POST":
        rdv.status = Appointment.Status.CANCELLED
        rdv.save()
    return redirect("mes_rdv", patient_id=rdv.patient_id)


class DeleteRdv(DeleteView):
    model = Appointment
    template_name = "AccountApp/delete_rdv.html"
    context_object_name = "rdv"
    success_url = reverse_lazy("list_patient")


class ListSpecialty(ListView):
    model = Specialty
    template_name = "account/list.html"
    context_object_name = "specialties"
    ordering = ["name"]


class DetailSpecialty(DetailView):
    model = Specialty
    template_name = "account/detail_specialty.html"
    context_object_name = "specialty"


class CreateSpecialty(CreateView):
    model = Specialty
    fields = ["name"]
    template_name = "account/create_specialty.html"
    success_url = reverse_lazy("list_specialty")
