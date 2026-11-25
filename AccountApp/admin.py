from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from AppointmentApp.models import Appointment

from .models import Doctor, Patient, Specialty, User


class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1


class DoctorPersoClass(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "license_number", "phone")
    list_filter = ("specialities",)
    search_fields = ("license_number", "last_name", "first_name")
    ordering = ("last_name",)
    inlines = [AppointmentStacked]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("license_number", "phone", "specialities")}),
    )


class PatientPersoClass(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "national_id", "phone", "birth_date")
    search_fields = ("last_name", "first_name", "national_id")
    ordering = ("last_name",)
    inlines = [AppointmentStacked]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )


class SpecialtyPersoClass(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {"fields": ("first_name", "last_name", "email")}),
    )


admin.site.register(User, CustomUserAdmin)
admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient, PatientPersoClass)
admin.site.register(Specialty, SpecialtyPersoClass)