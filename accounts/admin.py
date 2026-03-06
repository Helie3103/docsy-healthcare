from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, PatientProfile, DoctorProfile


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'role', 'is_staff', 'created_at']
    list_filter = ['role', 'is_staff', 'is_active']
    search_fields = ['username', 'email']

    fieldsets = UserAdmin.fieldsets + (
        ('Role & Dates', {'fields': ('role', 'created_at')}),
    )
    readonly_fields = ['created_at']


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'phone', 'blood_group']
    search_fields = ['user__username', 'name']


@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'specialization', 'experience']
    search_fields = ['user__username', 'name', 'specialization']
