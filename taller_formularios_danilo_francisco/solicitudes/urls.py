from django.urls import path
from . import views

urlpatterns = [
    path('', views.registrar_solicitud, name='solicitudes_form'),
    path('exito/', views.solicitudes_success, name='solicitudes_success'),
]
