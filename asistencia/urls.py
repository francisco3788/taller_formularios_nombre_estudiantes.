from django.urls import path
from . import views

urlpatterns = [
    path('', views.registrar_asistencia, name='asistencia_form'),
    path('exito/', views.asistencia_success, name='asistencia_success'),
]