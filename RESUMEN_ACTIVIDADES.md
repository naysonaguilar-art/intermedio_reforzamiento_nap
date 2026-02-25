# 📚 REFORZAMIENTO #03 - RESUMEN DE ACTIVIDADES

---

## 🎯 ACTIVIDAD 1: Listado completo de películas

### 📍 URL: `/peliculas/`

### 🔧 Vista (views.py):
```python
def peliculas_list(request):
    peliculas = Pelicula.objects.all()
    context = {'peliculas': peliculas}
    return render(request, 'cine/peliculas_list.html', context)
```

### 🎨 Template: `peliculas_list.html`
- Muestra tabla Bootstrap con: título, género, clasificación, duración_min
- Usa clases: `table`, `table-striped`, `table-hover`

### ✅ Para probar:
```
http://127.0.0.1:8000/peliculas/
```

---

## 🎯 ACTIVIDAD 2: Obtener UNA película por datos exactos (get)

### 📍 URL: `/peliculas/unica/`

### 🔧 Vista (views.py):
```python
def pelicula_unica(request):
    titulo = request.GET.get('titulo', '')
    clasificacion = request.GET.get('clasificacion', '')
    
    try:
        pelicula = Pelicula.objects.get(titulo=titulo, clasificacion=clasificacion)
    except Pelicula.DoesNotExist:
        pelicula = None
        mensaje = "No se encontró la película"
    
    return render(request, 'cine/pelicula_unica.html', context)
```

### 🎨 Template: `pelicula_unica.html`
- Formulario GET con inputs para título y clasificación
- Muestra detalle si existe
- Muestra mensaje de error si no existe

### ✅ Para probar:
```
http://127.0.0.1:8000/peliculas/unica/?titulo=Avatar&clasificacion=PG-13
```

---

## 🎯 ACTIVIDAD 3: Búsqueda por parte del título (contains)

### 📍 URL: `/peliculas/contiene/`

### 🔧 Vista (views.py):
```python
def peliculas_contiene(request):
    texto = request.GET.get('q', '')
    
    if texto:
        peliculas = Pelicula.objects.filter(titulo__icontains=texto)
    else:
        peliculas = []
    
    return render(request, 'cine/peliculas_contiene.html', context)
```

### 🎨 Template: `peliculas_contiene.html`
- Formulario GET con input "q"
- Tabla Bootstrap con resultados
- Muestra contador de resultados

### ✅ Para probar:
```
http://127.0.0.1:8000/peliculas/contiene/?q=man
http://127.0.0.1:8000/peliculas/contiene/?q=ava
```

---

## 🎯 ACTIVIDAD 4: Filtro por últimos caracteres (endswith)

### 📍 URL: `/peliculas/termina/`

### 🔧 Vista (views.py):
```python
def peliculas_termina(request):
    texto = request.GET.get('texto', '')
    
    if texto:
        peliculas = Pelicula.objects.filter(titulo__endswith=texto)
    else:
        peliculas = []
    
    return render(request, 'cine/peliculas_termina.html', context)
```

### 🎨 Template: `peliculas_termina.html`
- Formulario GET con input "texto"
- Tabla Bootstrap con películas que terminan con el texto

### ✅ Para probar:
```
http://127.0.0.1:8000/peliculas/termina/?texto=man
http://127.0.0.1:8000/peliculas/termina/?texto=ar
```

---

## 🎯 ACTIVIDAD 5: Ordenamiento mixto (2 campos)

### 📍 URL: `/funciones/orden-mixto/`

### 🔧 Vista (views.py):
```python
def funciones_orden_mixto(request):
    funciones = Funcion.objects.all().order_by('estado', '-fecha_hora')
    return render(request, 'cine/funciones_orden_mixto.html', {'funciones': funciones})
```

### 🎨 Template: `funciones_orden_mixto.html`
- Tabla con: película.titulo, estado, fecha_hora, precio
- Muestra badge verde/gris para estado activo/inactivo

### ✅ Para probar:
```
http://127.0.0.1:8000/funciones/orden-mixto/
```

---

## 🎯 ACTIVIDAD 6: Slicing - mostrar solo un rango

### 📍 URL: `/entradas/rango/`

### 🔧 Vista (views.py):
```python
def entradas_rango(request):
    entradas = Entrada.objects.all()[4:7]
    return render(request, 'cine/entradas_rango.html', {'entradas': entradas})
```

### 🎨 Template: `entradas_rango.html`
- Tabla con: codigo, asiento, vendido, fecha_venta
- Muestra solo las entradas del índice 4 al 6

### ✅ Para probar:
```
http://127.0.0.1:8000/entradas/rango/
```

---

## 🎯 ACTIVIDAD 7: Filtrar por prefijo (startswith)

### 📍 URL: `/snacks/prefijo/`

### 🔧 Vista (views.py):
```python
def snacks_prefijo(request):
    texto = request.GET.get('texto', '')
    
    if texto:
        snacks = Snackcompra.objects.filter(producto__startswith=texto)
    else:
        snacks = []
    
    return render(request, 'cine/snacks_prefijo.html', context)
```

### 🎨 Template: `snacks_prefijo.html`
- Formulario GET con input "texto"
- Tabla con: producto, cantidad, precio_unitario, entrada

### ✅ Para probar:
```
http://127.0.0.1:8000/snacks/prefijo/?texto=Co
http://127.0.0.1:8000/snacks/prefijo/?texto=Ca
```

---

## 🎯 ACTIVIDAD 8: Actualización masiva con update()

### 📍 URL: `/peliculas/actualizar/`

### 🔧 Vista (views.py):
```python
def peliculas_actualizar(request):
    nueva_clasificacion = request.GET.get('nueva_clasificacion', 'PG-13')
    pref = "A"  # Prefijo definido en la vista
    
    # Actualizar películas
    Pelicula.objects.filter(genero__startswith=pref).update(
        clasificacion=nueva_clasificacion
    )
    
    # Consultar actualizadas
    peliculas = Pelicula.objects.filter(genero__startswith=pref).order_by('titulo')
    
    return render(request, 'cine/peliculas_actualizar.html', context)
```

### 🎨 Template: `peliculas_actualizar.html`
- Formulario para cambiar clasificación
- Tabla con películas actualizadas
- Muestra prefijo aplicado

### ✅ Para probar:
```
http://127.0.0.1:8000/peliculas/actualizar/?nueva_clasificacion=R
http://127.0.0.1:8000/peliculas/actualizar/?nueva_clasificacion=PG
```

---

## 🎯 ACTIVIDAD 9: Eliminar una entrada por ID

### 📍 URL: `/entradas/<id>/eliminar/`

### 🔧 Vista (views.py):
```python
def entrada_eliminar(request, id):
    try:
        entrada = Entrada.objects.get(id=id)
        codigo_eliminado = entrada.codigo
        entrada.delete()
        mensaje = f"Entrada eliminada: {codigo_eliminado}"
    except Entrada.DoesNotExist:
        mensaje = "No existe esa entrada"
        codigo_eliminado = None
    
    return render(request, 'cine/entrada_eliminar.html', context)
```

### 🎨 Template: `entrada_eliminar.html`
- Muestra mensaje de éxito o error
- Muestra código de la entrada eliminada

### ✅ Para probar:
```
http://127.0.0.1:8000/entradas/1/eliminar/
http://127.0.0.1:8000/entradas/2/eliminar/
```

---

## 🎯 ACTIVIDAD 10: Actualizar precios con F expressions

### 📍 URL: `/snacks/actualizar-precios/`

### 🔧 Vista (views.py):
```python
from django.db.models import F

def snacks_actualizar_precios(request):
    min_precio = 10
    descuento = 2
    
    # Actualizar usando F expression
    Snackcompra.objects.filter(precio_unitario__gte=min_precio).update(
        precio_unitario=F('precio_unitario') - descuento
    )
    
    # Consultar actualizados
    snacks = Snackcompra.objects.filter(precio_unitario__gte=min_precio - descuento)
    
    return render(request, 'cine/snacks_actualizar_precios.html', context)
```

### 🎨 Template: `snacks_actualizar_precios.html`
- Tabla con snacks actualizados
- Muestra parámetros: min_precio y descuento
- Explica el uso de F expressions

### ✅ Para probar:
```
http://127.0.0.1:8000/snacks/actualizar-precios/
```

---

## 📋 CHECKLIST DE ENTREGA

- [ ] Las 10 vistas están implementadas
- [ ] Los 10 templates usan Bootstrap correctamente
- [ ] Las URLs están configuradas
- [ ] Los modelos tienen los campos necesarios
- [ ] Se ejecutaron las migraciones
- [ ] Se cargaron datos de prueba
- [ ] Se tomaron capturas de pantalla de cada actividad
- [ ] El código está subido a GitHub
- [ ] Se creó el PDF con las capturas

---

## 🎓 CONCEPTOS CLAVE APLICADOS

### ORM Django:
- ✅ `.all()` - Obtener todos los registros
- ✅ `.get()` - Obtener un registro específico (con manejo de excepciones)
- ✅ `.filter()` - Filtrar registros
- ✅ `__icontains` - Búsqueda que contiene (case insensitive)
- ✅ `__endswith` - Búsqueda por terminación
- ✅ `__startswith` - Búsqueda por inicio
- ✅ `__gte` - Mayor o igual que
- ✅ `.order_by()` - Ordenamiento
- ✅ `.update()` - Actualización masiva
- ✅ `.delete()` - Eliminación
- ✅ `F()` - Expresiones de campo para operaciones en BD
- ✅ Slicing `[4:7]` - Obtener rango específico

### Bootstrap:
- ✅ Tablas estilizadas
- ✅ Formularios
- ✅ Botones
- ✅ Badges (etiquetas)
- ✅ Cards
- ✅ Alerts
- ✅ Grid system (row/col)
- ✅ Navbar

---

¡Todo listo para tu entrega! 🎉
