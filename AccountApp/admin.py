from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils import timezone

from AppointmentApp.models import Appointment

from .models import Doctor, Patient, Specialty, User


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


@admin.register(Doctor)
class DoctorPersoClass(admin.ModelAdmin):
    list_display = (
        "last_name",
        "first_name",
        "license_number",
        "phone",
        "duree_rdv_confirmes_jour",
    )
    list_filter = ("specialities",)
    search_fields = ("license_number", "last_name", "first_name")
    ordering = ("last_name",)
    filter_horizontal = ("specialities",)
    list_per_page = 10
    inlines = [AppointmentStacked]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("license_number", "phone", "specialities")}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ("license_number",) if obj else ()

    @admin.display(description="Durée RDV confirmés du jour (min)")
    def duree_rdv_confirmes_jour(self, obj):
        today = timezone.localdate()
        rdvs = obj.appointments.filter(
            status=Appointment.Status.CONFIRMED,
            appointment_date__date=today,
        )
        return sum(rdv.duration_minutes for rdv in rdvs)


@admin.register(Patient)
class PatientPersoClass(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "national_id", "phone", "birth_date")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name",)
    list_per_page = 10
    inlines = [AppointmentStacked]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ("national_id",) if obj else ()


@admin.register(Specialty)
class SpecialtyPersoClass(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)
    list_per_page = 10


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("first_name", "last_name", "email")}),
    )
