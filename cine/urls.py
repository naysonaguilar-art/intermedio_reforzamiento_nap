from django.urls import path
from . import views

app_name = 'cine'

urlpatterns = [
    # Actividad 1: Listado completo de películas
    path('peliculas/', views.peliculas_list, name='peliculas_list'),
    
    # Actividad 2: Película única por datos exactos
    path('peliculas/unica/', views.pelicula_unica, name='pelicula_unica'),
    
    # Actividad 3: Búsqueda por parte del título
    path('peliculas/contiene/', views.peliculas_contiene, name='peliculas_contiene'),
    
    # Actividad 4: Filtro por últimos caracteres
    path('peliculas/termina/', views.peliculas_termina, name='peliculas_termina'),
    
    # Actividad 5: Ordenamiento mixto de funciones
    path('funciones/orden-mixto/', views.funciones_orden_mixto, name='funciones_orden_mixto'),
    
    # Actividad 6: Slicing de entradas
    path('entradas/rango/', views.entradas_rango, name='entradas_rango'),
    
    # Actividad 7: Filtrar snacks por prefijo
    path('snacks/prefijo/', views.snacks_prefijo, name='snacks_prefijo'),
    
    # Actividad 8: Actualización masiva de películas
    path('peliculas/actualizar/', views.peliculas_actualizar, name='peliculas_actualizar'),
    
    # Actividad 9: Eliminar entrada por ID
    path('entradas/<int:id>/eliminar/', views.entrada_eliminar, name='entrada_eliminar'),
    
    # Actividad 10: Actualizar precios de snacks
    path('snacks/actualizar-precios/', views.snacks_actualizar_precios, name='snacks_actualizar_precios'),
]
