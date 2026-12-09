
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "account"

urlpatterns = [
    path("", views.index, name="index"),
    path("affiche/", views.affiche, name="affiche"),
    path("bonjour/<str:classe>/", views.bonjour, name="bonjour"),
    path("medecins/", views.ListMedecin, name="list_medecins"),
    path("medecin/<int:doctor_id>/", views.DetailMedecin, name="detail_medecin"),

    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="AccountApp/login.html"
        ),
        name="login"
    ),
]
