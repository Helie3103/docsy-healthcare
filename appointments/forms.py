from django import forms
from .models import Appointment
from accounts.models import CustomUser


class BookAppointmentForm(forms.ModelForm):
    doctor = forms.ModelChoiceField(
        queryset=CustomUser.objects.filter(role='doctor'),
        empty_label="-- Select a Doctor --",
        widget=forms.Select(attrs={
            'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'
        })
    )

    date_time = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={
                'type': 'datetime-local',
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'
            }
        ),
        help_text="Pick your preferred date and time"
    )

    class Meta:
        model = Appointment
        fields = ['doctor', 'date_time']
