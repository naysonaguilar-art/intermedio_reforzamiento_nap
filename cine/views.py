from django.shortcuts import render
from django.db.models import F
from pelicula.models import Pelicula
from funcion.models import Funcion
from entrada.models import Entrada
from snackcompra.models import Snackcompra


# ==========================================
# ACTIVIDAD 1: Listado completo de películas
# ==========================================
def peliculas_list(request):
    """
    URL: /peliculas/
    Muestra todas las películas en una tabla Bootstrap
    """
    peliculas = Pelicula.objects.all()
    
    context = {
        'peliculas': peliculas
    }
    return render(request, 'cine/peliculas_list.html', context)


# ==========================================
# ACTIVIDAD 2: Obtener UNA película por datos exactos
# ==========================================
def pelicula_unica(request):
    """
    URL: /peliculas/unica/
    Busca una película específica por título y clasificación usando GET
    """
    titulo = request.GET.get('titulo', '')
    clasificacion = request.GET.get('clasificacion', '')
    
    pelicula = None
    mensaje = ""
    
    if titulo and clasificacion:
        try:
            pelicula = Pelicula.objects.get(titulo=titulo, clasificacion=clasificacion)
        except Pelicula.DoesNotExist:
            mensaje = "No se encontró la película"
    
    context = {
        'pelicula': pelicula,
        'mensaje': mensaje,
        'titulo': titulo,
        'clasificacion': clasificacion
    }
    return render(request, 'cine/pelicula_unica.html', context)


# ==========================================
# ACTIVIDAD 3: Búsqueda por parte del título (contains)
# ==========================================
def peliculas_contiene(request):
    """
    URL: /peliculas/contiene/
    Busca películas cuyo título contenga el texto especificado
    """
    texto = request.GET.get('q', '')
    peliculas = []
    
    if texto:
        peliculas = Pelicula.objects.filter(titulo__icontains=texto)
    
    context = {
        'peliculas': peliculas,
        'texto': texto
    }
    return render(request, 'cine/peliculas_contiene.html', context)


# ==========================================
# ACTIVIDAD 4: Filtro por últimos caracteres (endswith)
# ==========================================
def peliculas_termina(request):
    """
    URL: /peliculas/termina/
    Busca películas cuyo título termine con el texto especificado
    """
    texto = request.GET.get('texto', '')
    peliculas = []
    
    if texto:
        peliculas = Pelicula.objects.filter(titulo__endswith=texto)
    
    context = {
        'peliculas': peliculas,
        'texto': texto
    }
    return render(request, 'cine/peliculas_termina.html', context)


# ==========================================
# ACTIVIDAD 5: Ordenamiento mixto de funciones
# ==========================================
def funciones_orden_mixto(request):
    """
    URL: /funciones/orden-mixto/
    Ordena funciones por estado (ascendente) y fecha_hora (descendente)
    """
    funciones = Funcion.objects.all().order_by('estado', '-fecha_hora')
    
    context = {
        'funciones': funciones
    }
    return render(request, 'cine/funciones_orden_mixto.html', context)


# ==========================================
# ACTIVIDAD 6: Slicing - mostrar solo un rango
# ==========================================
def entradas_rango(request):
    """
    URL: /entradas/rango/
    Muestra solo las entradas del índice 4 al 6 (slicing [4:7])
    """
    entradas = Entrada.objects.all()[4:7]
    
    context = {
        'entradas': entradas
    }
    return render(request, 'cine/entradas_rango.html', context)


# ==========================================
# ACTIVIDAD 7: Filtrar por prefijo (startswith) en snacks
# ==========================================
def snacks_prefijo(request):
    """
    URL: /snacks/prefijo/
    Busca snacks cuyo producto comience con el texto especificado
    """
    texto = request.GET.get('texto', '')
    snacks = []
    
    if texto:
        snacks = Snackcompra.objects.filter(producto__startswith=texto)
    
    context = {
        'snacks': snacks,
        'texto': texto
    }
    return render(request, 'cine/snacks_prefijo.html', context)


# ==========================================
# ACTIVIDAD 8: Actualización masiva con update()
# ==========================================
def peliculas_actualizar(request):
    """
    URL: /peliculas/actualizar/
    Actualiza masivamente la clasificación de películas filtradas por prefijo
    """
    nueva_clasificacion = request.GET.get('nueva_clasificacion', 'PG-13')
    
    # Prefijo definido en la vista (puedes cambiarlo)
    pref = "A"  # Ejemplo: películas cuyo género empiece con "A" (Acción, Aventura, etc)
    
    # Actualizar películas que coincidan con el prefijo
    Pelicula.objects.filter(genero__startswith=pref).update(clasificacion=nueva_clasificacion)
    
    # Consultar las películas actualizadas
    peliculas = Pelicula.objects.filter(genero__startswith=pref).order_by('titulo')
    
    context = {
        'peliculas': peliculas,
        'nueva_clasificacion': nueva_clasificacion,
        'prefijo': pref
    }
    return render(request, 'cine/peliculas_actualizar.html', context)


# ==========================================
# ACTIVIDAD 9: Eliminar una entrada por ID
# ==========================================
def entrada_eliminar(request, id):
    """
    URL: /entradas/<id>/eliminar/
    Elimina una entrada específica por su ID
    """
    mensaje = ""
    codigo_eliminado = None
    
    try:
        entrada = Entrada.objects.get(id=id)
        codigo_eliminado = entrada.codigo
        entrada.delete()
        mensaje = f"Entrada eliminada: {codigo_eliminado}"
    except Entrada.DoesNotExist:
        mensaje = "No existe esa entrada"
    
    context = {
        'mensaje': mensaje,
        'codigo': codigo_eliminado
    }
    return render(request, 'cine/entrada_eliminar.html', context)


# ==========================================
# ACTIVIDAD 10: Actualizar precios con F expressions
# ==========================================
def snacks_actualizar_precios(request):
    """
    URL: /snacks/actualizar-precios/
    Actualiza precios de snacks usando F expressions
    Aplica descuento a snacks con precio >= min_precio
    """
    # Valores definidos en la vista
    min_precio = 10  # Precio mínimo para aplicar descuento
    descuento = 2    # Monto a descontar
    
    # Actualizar precios usando F expression
    Snackcompra.objects.filter(precio_unitario__gte=min_precio).update(
        precio_unitario=F('precio_unitario') - descuento
    )
    
    # Consultar los snacks actualizados
    snacks = Snackcompra.objects.filter(precio_unitario__gte=min_precio - descuento)
    
    context = {
        'snacks': snacks,
        'min_precio': min_precio,
        'descuento': descuento
    }
    return render(request, 'cine/snacks_actualizar_precios.html', context)
