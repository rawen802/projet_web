
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Appointment


# Afficher les rendez-vous du patient connecté
@login_required
def mes_rendez_vous(request):
    patient = request.user.patient

    appointments = Appointment.objects.filter(
        patient=patient
    ).order_by('appointment_date')

    return render(
        request,
        'AppointmentApp/mes_rendez_vous.html',
        {'appointments': appointments}
    )


# Afficher les rendez-vous selon leur statut
def ListRdv(request, status):

    status_dict = {
        'en-attente': 'PENDING',
        'confirme': 'CONFIRMED',
        'annule': 'CANCELLED',
    }

    appointments = Appointment.objects.filter(
        status=status_dict[status]
    )

    context = {
        'appointments': appointments,
        'status': status,
    }

    return render(
        request,
        'AppointmentApp/ListRdv.html',
        context
    )


# Afficher les détails d'un rendez-vous
def DetailRdv(request, patient_id, rdv_id):

    rdv = get_object_or_404(
        Appointment,
        id=rdv_id,
        patient_id=patient_id
    )

    context = {
        'rdv': rdv,
    }

    return render(
        request,
        'AppointmentApp/DetailRdv.html',
        context
    )
