from django.contrib import admin
from .models import Solicitud

@admin.register(Solicitud)
class SolicitudAdmin(admin.ModelAdmin):
    list_display = ('asunto', 'tipo_solicitud', 'nombre_solicitante', 'fecha_solicitud')
    search_fields = ('asunto', 'nombre_solicitante', 'documento_identidad', 'correo')
    list_filter = ('tipo_solicitud', 'fecha_solicitud')
