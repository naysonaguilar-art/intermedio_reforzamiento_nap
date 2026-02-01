from django.contrib import admin

from funcion import models
from funcion import models

from funcion.models import Funcion

#admin.site.register(Funcion)
@admin.register(Funcion)
class FuncionAdmin(admin.ModelAdmin):
    list_display = ("pelicula", "estado", )
    list_filter = ("estado", "fecha_hora", )
    search_fields = ("estado",)