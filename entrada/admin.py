from django.contrib import admin

# Register your models here.
from entrada.models import Entrada

#admin.site.register(Entrada)
@admin.register(Entrada)
class EntradaAdmin(admin.ModelAdmin):
    list_display = ("asiento", "vendido", "funcion",)
