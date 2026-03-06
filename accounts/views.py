from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import PatientProfile, DoctorProfile
from .forms import RegisterForm, PatientProfileForm, DoctorProfileForm


def register_view(request):
    print("---- ENTER register_view ----")
    print("---- request in register_view:", request)
    print("---- request.user in register_view:", request.user)

    if request.user.is_authenticated:
        print("---- user already authenticated, redirecting to dashboard")
        return redirect('dashboard')

    print("---- request.method in register_view:", request.method)

    if request.method == 'POST':
        print("---- request.POST in register_view:", request.POST)
        print("---- request.FILES in register_view:", request.FILES)

        form = RegisterForm(request.POST, request.FILES)
        print("---- form instance in register_view:", form)

        if form.is_valid():
            print("---- form is valid")

            user = form.save()
            print("---- user in register_view after save:", user)
            print("---- user.role in register_view:", user.role)

            if user.role == 'patient':
                print("---- creating PatientProfile for user:", user)

                patient_profile = PatientProfile.objects.create(user=user)
                print("---- patient_profile created:", patient_profile)

            elif user.role == 'doctor':
                certificate_file = form.cleaned_data.get('certificate')
                print("---- certificate_file:", certificate_file)

                doctor_profile = DoctorProfile.objects.create(
                    user=user,
                    certificate=certificate_file
                )

                print("---- doctor_profile created:", doctor_profile)

            messages.success(request, "Account created! Please log in.")
            print("---- redirecting to login")
            return redirect('login')

        else:
            print("---- form errors:", form.errors)
            messages.error(request, "Please fix the errors below.")

    else:
        print("---- request.method is GET")

        form = RegisterForm()
        print("---- empty form created:", form)

    print("---- rendering register template")

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    print("---- ENTER login_view ----")
    print("---- request in login_view:", request)
    print("---- request.user in login_view:", request.user)

    if request.user.is_authenticated:
        print("---- user already authenticated, redirecting to dashboard")
        return redirect('dashboard')

    print("---- request.method in login_view:", request.method)

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        print("---- username in login_view:", username)
        print("---- password in login_view:", password)

        user = authenticate(request, username=username, password=password)
        print("---- user after authenticate:", user)

        if user is not None:
            print("---- user authenticated successfully")

            login(request, user)
            print("---- user logged in:", user)

            messages.success(request, f"Welcome back, {user.username}!")
            print("---- redirecting to dashboard")

            return redirect('dashboard')

        else:
            print("---- authentication failed")

            messages.error(request, "Invalid username or password.")

    print("---- rendering login template")

    return render(request, 'accounts/login.html')


def logout_view(request):
    print("---- ENTER logout_view ----")
    print("---- request.user before logout:", request.user)

    logout(request)

    print("---- user logged out")

    messages.success(request, "You have been logged out.")

    print("---- redirecting to login")

    return redirect('login')


@login_required
def dashboard_view(request):
    print("---- ENTER dashboard_view ----")

    user = request.user
    print("---- user in dashboard_view:", user)
    print("---- user.role:", getattr(user, "role", None))
    print("---- user.is_superuser:", user.is_superuser)

    if user.is_superuser:
        print("---- redirecting to admin")
        return redirect('/admin/')

    elif user.role == 'patient':
        print("---- redirecting to patient_dashboard")
        return redirect('patient_dashboard')

    elif user.role == 'doctor':
        print("---- redirecting to doctor_dashboard")
        return redirect('doctor_dashboard')

    else:
        print("---- unknown role, redirecting to login")
        return redirect('login')


@login_required
def patient_dashboard(request):
    print("---- ENTER patient_dashboard ----")
    print("---- request.user:", request.user)
    print("---- request.user.role:", request.user.role)

    if request.user.role != 'patient':
        print("---- user not patient, redirecting to dashboard")
        return redirect('dashboard')

    from appointments.models import Appointment
    from records.models import MedicalRecord
    from .models import PatientProfile

    upcoming = Appointment.objects.filter(
        patient=request.user,
        status='approved'
    ).order_by('date_time')[:5]

    print("---- upcoming appointments:", upcoming)

    records = MedicalRecord.objects.filter(
        patient=request.user
    ).order_by('-uploaded_at')[:5]

    print("---- medical records:", records)

    profile, created = PatientProfile.objects.get_or_create(user=request.user)

    print("---- patient profile:", profile)
    print("---- profile created:", created)

    return render(request, 'dashboard/patient.html', {
        'upcoming': upcoming,
        'records': records,
        'profile': profile,
    })


@login_required
def doctor_dashboard(request):
    print("---- ENTER doctor_dashboard ----")
    print("---- request.user:", request.user)

    if request.user.role != 'doctor':
        print("---- user not doctor, redirecting")
        return redirect('dashboard')

    from appointments.models import Appointment

    pending = Appointment.objects.filter(
        doctor=request.user,
        status='pending'
    ).order_by('date_time')

    print("---- pending appointments:", pending)

    all_appointments = Appointment.objects.filter(
        doctor=request.user
    ).order_by('-date_time')[:10]

    print("---- all appointments:", all_appointments)

    return render(request, 'dashboard/doctor.html', {
        'pending': pending,
        'all_appointments': all_appointments,
    })


@login_required
def profile_view(request):
    print("---- ENTER profile_view ----")

    user = request.user
    print("---- user:", user)
    print("---- user.role:", user.role)

    profile = None

    if user.role == 'patient':
        profile, created = PatientProfile.objects.get_or_create(user=user)
        print("---- patient profile:", profile)
        print("---- profile created:", created)

    elif user.role == 'doctor':
        profile, created = DoctorProfile.objects.get_or_create(user=user)
        print("---- doctor profile:", profile)
        print("---- profile created:", created)

    return render(request, 'accounts/profile.html', {
        'profile': profile,
    })


@login_required
def edit_profile_view(request):
    print("---- ENTER edit_profile_view ----")

    user = request.user
    print("---- user:", user)
    print("---- user.role:", user.role)

    if user.role == 'patient':
        profile, created = PatientProfile.objects.get_or_create(user=user)
        FormClass = PatientProfileForm

        print("---- patient profile:", profile)

    elif user.role == 'doctor':
        profile, created = DoctorProfile.objects.get_or_create(user=user)
        FormClass = DoctorProfileForm

        print("---- doctor profile:", profile)

    else:
        print("---- invalid role redirecting")
        return redirect('dashboard')

    print("---- request.method:", request.method)

    if request.method == 'POST':

        print("---- POST data:", request.POST)
        print("---- FILES data:", request.FILES)

        form = FormClass(request.POST, request.FILES, instance=profile)
        print("---- form instance:", form)

        if form.is_valid():
            print("---- form valid")

            saved_profile = form.save()
            print("---- saved profile:", saved_profile)

            messages.success(request, "Profile updated successfully!")

            print("---- redirecting to profile")

            return redirect('profile')

        else:
            print("---- form errors:", form.errors)

            messages.error(request, "Please fix the errors below.")

    else:
        form = FormClass(instance=profile)
        print("---- GET form instance:", form)

    return render(request, 'accounts/edit_profile.html', {'form': form})