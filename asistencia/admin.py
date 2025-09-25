from django.contrib import admin
from .models import Asistencia

@admin.register(Asistencia)
class AsistenciaAdmin(admin.ModelAdmin):
    list_display = ('nombre_completo', 'documento_identidad', 'correo', 'fecha_asistencia', 'presente')
    search_fields = ('nombre_completo', 'documento_identidad', 'correo')
    list_filter = ('presente', 'fecha_asistencia')