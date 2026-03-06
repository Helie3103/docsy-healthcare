from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('doctor', 'Doctor'),
        ('patient', 'Patient'),
    )

    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='patient',
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.username} ({self.role})"

    def is_doctor(self):
        return self.role == 'doctor'

    def is_patient(self):
        return self.role == 'patient'

class PatientProfile(models.Model):

    BLOOD_GROUP_CHOICES = [
        ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'),
        ('AB+', 'AB+'), ('AB-', 'AB-'),
        ('O+', 'O+'), ('O-', 'O-'),
    ]

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
        ('other', 'Other'),
        ('prefer_not', 'Prefer not to say'),
    ]

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='patient_profile'
    )

    name = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=13, blank=True)
    gender = models.CharField(max_length=15, choices=GENDER_CHOICES, blank=True)
    birthday = models.DateField(null=True, blank=True, help_text="Your date of birth")
    allergies = models.TextField(blank=True, help_text="List any known allergies (e.g. Penicillin, Peanuts)")
    height = models.DecimalField(
        max_digits=5, decimal_places=2,
        null=True, blank=True,
        help_text="Height in cm"
    )
    weight = models.DecimalField(
        max_digits=5, decimal_places=2,
        null=True, blank=True,
        help_text="Weight in kg"
    )
    blood_group = models.CharField(max_length=5, choices=BLOOD_GROUP_CHOICES, blank=True)

    def __str__(self):
        return f"Patient Profile: {self.name or self.user.username}"

    @property
    def age(self):
        if not self.birthday:
            return None
        from datetime import date
        today = date.today()
        born = self.birthday

        age = today.year - born.year - (
            (today.month, today.day) < (born.month, born.day)
        )
        return age

    @property
    def bmi(self):
        if not self.height or not self.weight:
            return None
        height_in_metres = float(self.height) / 100
        bmi_value = float(self.weight) / (height_in_metres ** 2)
        return round(bmi_value, 1)   # rounded to 1 decimal place

    @property
    def bmi_category(self):
       
        bmi = self.bmi
        if bmi is None:
            return {'label': 'N/A', 'color': 'gray'}
        if bmi < 18.5:
            return {'label': 'Underweight', 'color': 'blue'}
        elif bmi < 25.0:
            return {'label': 'Normal weight', 'color': 'green'}
        elif bmi < 30.0:
            return {'label': 'Overweight', 'color': 'yellow'}
        else:
            return {'label': 'Obese', 'color': 'red'}

class DoctorProfile(models.Model):

    user = models.OneToOneField(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='doctor_profile'
    )
    name = models.CharField(max_length=100, blank=True)
    specialization = models.CharField(max_length=100, blank=True)
    qualification = models.CharField(max_length=100, blank=True)
    experience = models.PositiveIntegerField(
        default=0,
        help_text="Years of experience"
    )
    certificate = models.FileField(
        upload_to='certificates/',
        blank=True,
        null=True,
        help_text="Upload your medical certificate"
    )

    def __str__(self):
        return f"Dr. {self.name or self.user.username}"
