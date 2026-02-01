from django.contrib import admin

# Register your models here.
from pelicula.models import Pelicula

#admin.site.register(Pelicula)
@admin.register(Pelicula)
class PeliculaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "clasificacion")
    search_fields = ("titulo", )
    list_filter = ("clasificacion",)