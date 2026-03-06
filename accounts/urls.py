from django.urls import path
from . import views

urlpatterns = [
    # Home / root → dashboard
    path('', views.dashboard_view, name='home'),

    # Auth
    path('accounts/register/', views.register_view, name='register'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),

    # Dashboard (redirects based on role)
    path('dashboard/', views.dashboard_view, name='dashboard'),

    # Role-specific dashboards
    path('dashboard/patient/', views.patient_dashboard, name='patient_dashboard'),
    path('dashboard/doctor/', views.doctor_dashboard, name='doctor_dashboard'),

    # Profile
    path('profile/', views.profile_view, name='profile'),
    path('profile/edit/', views.edit_profile_view, name='edit_profile'),
]
