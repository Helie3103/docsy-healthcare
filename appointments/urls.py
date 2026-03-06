from django.urls import path
from . import views

urlpatterns = [
    # Patient: Book a new appointment
    path('book/', views.book_appointment, name='book_appointment'),

    # Patient: View my appointments
    path('my/', views.my_appointments, name='my_appointments'),

    # Doctor: View all appointment requests
    path('doctor/', views.doctor_appointments, name='doctor_appointments'),

    # Doctor: Approve or reject an appointment
    path('<int:appointment_id>/<str:action>/', views.update_appointment_status, name='update_appointment_status'),
]
