
from django.urls import path, re_path
from . import views

app_name = "appointment"

urlpatterns = [
    path(
        'mes-rdv/',
        views.mes_rendez_vous,
        name='mes_rdv'
    ),

    re_path(
        r'^rendez-vous/(?P<status>en-attente|confirme|annule)/$',
        views.ListRdv,
        name='list_rdv'
    ),

    path(
        '<int:patient_id>/<int:rdv_id>/',
        views.DetailRdv,
        name='detail_rdv'
    ),
]
