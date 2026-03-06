from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, PatientProfile, DoctorProfile


class RegisterForm(UserCreationForm):
  
    email = forms.EmailField(required=True)
    certificate = forms.FileField(
        required=False,
        help_text="Required for doctors. Upload your medical degree or practice certificate (PDF or image).",
        widget=forms.ClearableFileInput(attrs={
            'accept': '.pdf,.jpg,.jpeg,.png',
        })
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2', 'role']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'
            })

    def clean(self):
      
        cleaned_data = super().clean()
        role = cleaned_data.get('role')
        certificate = cleaned_data.get('certificate')

        if role == 'doctor' and not certificate:
            self.add_error(
                'certificate',
                'A certificate is required for doctor registration. Please upload your medical certificate.'
            )

        return cleaned_data


class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        fields = [
            'name', 'phone', 'gender', 'birthday',
            'height', 'weight', 'blood_group', 'allergies',
        ]
        widgets = {
            'birthday': forms.DateInput(attrs={'type': 'date'}),
            'allergies': forms.Textarea(attrs={'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'
            })


class DoctorProfileForm(forms.ModelForm):
    """Form for doctors to edit their profile."""

    class Meta:
        model = DoctorProfile
        fields = ['name', 'specialization', 'qualification', 'experience', 'certificate']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'
            })