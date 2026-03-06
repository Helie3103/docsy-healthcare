from django import forms
from .models import MedicalRecord


class MedicalRecordForm(forms.ModelForm):

    class Meta:
        model = MedicalRecord
        fields = ['title', 'file']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].widget.attrs.update({
            'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500',
            'placeholder': 'e.g. Blood Test Results - March 2024'
        })
        self.fields['file'].widget.attrs.update({
            'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-teal-500'
        })
