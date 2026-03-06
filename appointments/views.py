
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Appointment
from .forms import BookAppointmentForm

@login_required
def book_appointment(request):
    if request.user.role != 'patient':
        messages.error(request, "Only patients can book appointments.")
        return redirect('dashboard')

    if request.method == 'POST':
        form = BookAppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = request.user   # set the logged-in patient
            appointment.status = 'pending'
            appointment.save()
            messages.success(request, "Appointment booked! Waiting for doctor's approval.")
            return redirect('my_appointments')
        else:
            messages.error(request, "Please fix the errors below.")
    else:
        form = BookAppointmentForm()

    return render(request, 'appointments/book.html', {'form': form})

@login_required
def my_appointments(request):
    if request.user.role != 'patient':
        return redirect('dashboard')

    appointments = Appointment.objects.filter(
        patient=request.user
    ).order_by('-created_at')

    return render(request, 'appointments/patient_list.html', {
        'appointments': appointments
    })


# ─────────────────────────────────────────────
# DOCTOR APPOINTMENTS (Doctor)
# ─────────────────────────────────────────────
@login_required
def doctor_appointments(request):
    """
    Shows a doctor all appointment requests made to them.
    Includes pending, approved, and rejected.
    """
    if request.user.role != 'doctor':
        return redirect('dashboard')

    appointments = Appointment.objects.filter(
        doctor=request.user
    ).order_by('date_time')

    return render(request, 'appointments/doctor_list.html', {
        'appointments': appointments
    })


# ─────────────────────────────────────────────
# UPDATE STATUS (Doctor approves or rejects)
# ─────────────────────────────────────────────
@login_required
def update_appointment_status(request, appointment_id, action):
    """
    Allows a doctor to approve or reject an appointment.
    'action' can be 'approve' or 'reject'.
    """
    if request.user.role != 'doctor':
        messages.error(request, "Only doctors can update appointment status.")
        return redirect('dashboard')

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id,
        doctor=request.user  # make sure this appointment belongs to this doctor
    )

    if action == 'approve':
        appointment.status = 'approved'
        messages.success(request, "Appointment approved.")
    elif action == 'reject':
        appointment.status = 'rejected'
        messages.warning(request, "Appointment rejected.")

    appointment.save()
    return redirect('doctor_appointments')
