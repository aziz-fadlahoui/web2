from django.urls import path

from . import views

urlpatterns = [
    path("login/", views.PatientLoginView.as_view(), name="login"),
    path("logout/", views.PatientLogoutView.as_view(), name="logout"),
    path("home/", views.home, name="home"),
    path("home/specialties/", views.ListSpecialty.as_view(), name="list_specialty"),
    path("home/specialties/create/", views.CreateSpecialty.as_view(), name="create_specialty"),
    path("home/specialties/<int:pk>/", views.DetailSpecialty.as_view(), name="detail_specialty"),
    path("home/<str:classe>/", views.bonjour, name="bonjour"),
    path("medecins/", views.ListMedecin.as_view(), name="list_medecin"),
    path("medecins/<int:doctor_id>/", views.DetailMedecin, name="detail_medecin"),
    path("patients/", views.ListPatient.as_view(), name="list_patient"),
    path("patients/<int:patient_id>/rdv/", views.MesRdv, name="mes_rdv"),
    path("patients/rdv/<int:pk>/update/", views.UpdateRdv.as_view(), name="update_rdv"),
    path("patients/rdv/<int:rdv_id>/annuler/", views.annuler_rdv, name="annuler_rdv"),
    path("patients/rdv/<int:pk>/delete/", views.DeleteRdv.as_view(), name="delete_rdv"),
]
