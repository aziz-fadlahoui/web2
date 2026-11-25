from django.contrib import admin

from .models import Appointment


@admin.action(description="make them confirmed")
def confirmed_appointment(model, req, queryset):
    queryset.update(status="CONFIRMED")


@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirmed_appointment]
    list_display = ("reason", "status", "duration_minutes", "appointment_date")
    list_filter = ("status", "appointment_date")
    list_editable = ("status",)
    search_fields = ("reason", "status")
    ordering = ("-appointment_date",)
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Participants", {"fields": ("doctor", "patient")}),
        ("Planification", {"fields": ("appointment_date", "duration_minutes", "status")}),
        ("Dossier", {"fields": ("reason", "prescription")}),
        ("Suivi", {"fields": ("created_at", "updated_at")}),
    )