
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Doctor


def index(request):
    return HttpResponse("You are looking to the index page.")


def affiche(request):
    context = {'classe': "3A33"}
    return render(request, 'affiche.html', context)


def bonjour(request, classe):
    return HttpResponse(f"Bonjour {classe}")


def ListMedecin(request):
    medecins = Doctor.objects.all().order_by('username')

    context = {
        'medecins': medecins
    }

    return render(request, 'AccountApp/ListMedecin.html', context)


def DetailMedecin(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)

    appointments = doctor.appointments.all()

    context = {
        'doctor': doctor,
        'specialties': doctor.specialties.all(),
        'appointments': appointments,
    }

    return render(request, 'AccountApp/DetailMedecin.html', context)
