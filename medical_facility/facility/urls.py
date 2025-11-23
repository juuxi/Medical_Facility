from django.urls import path

from . import views

app_name = 'facility'

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('add_appointment', views.add_appointment, name='appointment'),
    path('add_doctor', views.AddDoctor.as_view(), name='doctor'),
    path('add_patient', views.AddPatient.as_view(), name='patient'),
    path('add_medication', views.AddMedication.as_view(), name='medication'),
    path('add_prescription', views.AddPrescription.as_view(), name='prescription'),
    path('add_symptom', views.AddSymptom.as_view(), name='symptom'),
    path('view_appointments', views.ListAppointments.as_view(), name='view_appointments'),
    path('<int:pk>/appointment_detail', views.AppointmentsDetailView.as_view(), name='appointment_detail'),
] 