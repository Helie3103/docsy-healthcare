import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import FileResponse, Http404

from .models import MedicalRecord
from .forms import MedicalRecordForm


@login_required
def upload_record(request):

    if request.user.role != 'patient':
        messages.error(request, "Only patients can upload medical records.")
        return redirect('dashboard')

    if request.method == 'POST':
        form = MedicalRecordForm(request.POST, request.FILES)
        if form.is_valid():
            record = form.save(commit=False)
            record.patient = request.user
            record.save()
            messages.success(request, "Medical record uploaded successfully!")
            return redirect('my_records')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = MedicalRecordForm()

    return render(request, 'records/upload.html', {'form': form})

@login_required
def my_records(request):

    if request.user.role != 'patient':
        return redirect('dashboard')

    records = MedicalRecord.objects.filter(
        patient=request.user
    ).order_by('-uploaded_at')

    return render(request, 'records/list.html', {'records': records})


@login_required
def edit_record(request, record_id):

    if request.user.role != 'patient':
        messages.error(request, "Only patients can edit records.")
        return redirect('dashboard')

    record = get_object_or_404(MedicalRecord, id=record_id, patient=request.user)

    if request.method == 'POST':
        form = MedicalRecordForm(request.POST, request.FILES, instance=record)
        if form.is_valid():
            updated = form.save(commit=False)

            new_file = request.FILES.get('file')
            if new_file:
                old_file_path = record.file.path
                if os.path.exists(old_file_path):
                    os.remove(old_file_path)

            updated.save()
            messages.success(request, "Record updated successfully!")
            return redirect('my_records')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = MedicalRecordForm(instance=record)

    return render(request, 'records/edit.html', {
        'form': form,
        'record': record,
    })



@login_required
def delete_record(request, record_id):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can delete records.")
        return redirect('dashboard')

    record = get_object_or_404(MedicalRecord, id=record_id, patient=request.user)

    if request.method == 'POST':

        file_path = record.file.path
        if os.path.exists(file_path):
            os.remove(file_path)

        record.delete()
        messages.success(request, f'"{record.title}" has been deleted.')
        return redirect('my_records')
    return render(request, 'records/delete_confirm.html', {'record': record})


@login_required
def download_record(request, record_id):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can download records.")
        return redirect('dashboard')

    record = get_object_or_404(MedicalRecord, id=record_id, patient=request.user)

    file_path = record.file.path

    if not os.path.exists(file_path):
        raise Http404("File not found on the server.")

    response = FileResponse(
        open(file_path, 'rb'),
        as_attachment=True,           # <-- this makes it download, not open
        filename=record.filename()    # uses the filename() method from the model
    )
    return response