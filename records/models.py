from django.db import models
from accounts.models import CustomUser


class MedicalRecord(models.Model):

    patient = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='medical_records',
        limit_choices_to={'role': 'patient'}
    )

    title = models.CharField(
        max_length=200,
        help_text="A short name for this record (e.g. 'Blood Test - Jan 2024')"
    )

    file = models.FileField(
        upload_to='medical_records/',
        help_text="Upload a PDF, image, or document"
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.title} — {self.patient.username}"

    def filename(self):
        import os
        return os.path.basename(self.file.name)
