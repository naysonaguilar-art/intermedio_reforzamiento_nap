# 🎬 REFORZAMIENTO #03 - CINEMA NAP
## Especialización en Python - UNMSM

---

## 📋 CONTENIDO DEL REFORZAMIENTO

Este reforzamiento implementa 10 actividades relacionadas con el ORM de Django y Bootstrap:

### ✅ ACTIVIDADES IMPLEMENTADAS:

1. **Listado completo de películas** - `/peliculas/`
2. **Película única por datos exactos** - `/peliculas/unica/`
3. **Búsqueda por parte del título (contains)** - `/peliculas/contiene/`
4. **Filtro por últimos caracteres (endswith)** - `/peliculas/termina/`
5. **Ordenamiento mixto de funciones** - `/funciones/orden-mixto/`
6. **Slicing de entradas** - `/entradas/rango/`
7. **Filtrar snacks por prefijo (startswith)** - `/snacks/prefijo/`
8. **Actualización masiva con update()** - `/peliculas/actualizar/`
9. **Eliminar entrada por ID** - `/entradas/<id>/eliminar/`
10. **Actualizar precios con F expressions** - `/snacks/actualizar-precios/`

---

## 🔧 CAMBIOS REALIZADOS EN LOS MODELOS

### ⚠️ IMPORTANTE: Se actualizaron los siguientes modelos:

**1. Modelo `Pelicula` (pelicula/models.py):**
- ✅ Agregado campo: `genero` (CharField)
- ✅ Renombrado: `duracion` → `duracion_min`

**2. Modelo `Entrada` (entrada/models.py):**
- ✅ Agregado campo: `codigo` (CharField)
- ✅ Agregado campo: `fecha_venta` (DateField)

**3. Modelo `Snackcompra` (snackcompra/models.py):**
- ✅ Agregado campo: `cantidad` (IntegerField)

---

## 🚀 PASOS PARA EJECUTAR EL PROYECTO

### 1️⃣ Activar el entorno virtual

**Windows:**
```bash
cd REFORZAMIENTO\clases\app_cinema_nap
..\venv_nayson_aguilar\Scripts\activate
```

**Linux/Mac:**
```bash
cd REFORZAMIENTO/clases/app_cinema_nap
source ../venv_nayson_aguilar/bin/activate
```

### 2️⃣ Crear y aplicar migraciones (OBLIGATORIO)

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3️⃣ Crear datos de prueba

Puedes usar el admin de Django o crear un archivo de fixtures. 

**Opción A: Usar el Admin**
```bash
python manage.py createsuperuser
python manage.py runserver
```
Luego ve a: `http://127.0.0.1:8000/admin/`

**Opción B: Cargar datos de ejemplo (ver script_datos_ejemplo.py)**

### 4️⃣ Ejecutar el servidor

```bash
python manage.py runserver
```

### 5️⃣ Probar las URLs

Accede a las siguientes URLs en tu navegador:

1. http://127.0.0.1:8000/peliculas/
2. http://127.0.0.1:8000/peliculas/unica/?titulo=Avatar&clasificacion=PG-13
3. http://127.0.0.1:8000/peliculas/contiene/?q=man
4. http://127.0.0.1:8000/peliculas/termina/?texto=man
5. http://127.0.0.1:8000/funciones/orden-mixto/
6. http://127.0.0.1:8000/entradas/rango/
7. http://127.0.0.1:8000/snacks/prefijo/?texto=Co
8. http://127.0.0.1:8000/peliculas/actualizar/?nueva_clasificacion=R
9. http://127.0.0.1:8000/entradas/1/eliminar/
10. http://127.0.0.1:8000/snacks/actualizar-precios/

---

## 📁 ESTRUCTURA DE ARCHIVOS CREADOS

```
app_cinema_nap/
├── cine/                           # Nueva app creada
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py                    # 10 vistas implementadas
│   ├── urls.py                     # 10 rutas configuradas
│   ├── migrations/
│   │   └── __init__.py
│   └── templates/
│       └── cine/
│           ├── base.html           # Template base con Bootstrap
│           ├── peliculas_list.html
│           ├── pelicula_unica.html
│           ├── peliculas_contiene.html
│           ├── peliculas_termina.html
│           ├── funciones_orden_mixto.html
│           ├── entradas_rango.html
│           ├── snacks_prefijo.html
│           ├── peliculas_actualizar.html
│           ├── entrada_eliminar.html
│           └── snacks_actualizar_precios.html
│
├── pelicula/models.py              # MODIFICADO
├── entrada/models.py               # MODIFICADO
├── snackcompra/models.py           # MODIFICADO
├── app_cinema_nap/
│   ├── settings.py                 # MODIFICADO (agregada app 'cine')
│   └── urls.py                     # MODIFICADO (incluye cine.urls)
```

---

## 🎨 TECNOLOGÍAS UTILIZADAS

- ✅ Django 6.0+
- ✅ Bootstrap 5.3.8 (vía CDN)
- ✅ ORM de Django (queries, filters, F expressions)
- ✅ Templates con herencia

---

## 📸 CAPTURAS DE PANTALLA

Para cumplir con el reforzamiento, debes tomar capturas de pantalla de:

1. Cada una de las 10 URLs funcionando
2. El código de las vistas importantes
3. Los templates HTML
4. Las migraciones aplicadas

---

## 🔄 COMANDOS GIT PARA SUBIR AL REPOSITORIO

```bash
git add .
git commit -am "cambios para mi 3er reforzamiento"
git push origin master
```

---

## ⚠️ NOTAS IMPORTANTES

1. **Migraciones obligatorias:** Debes ejecutar `makemigrations` y `migrate` porque se modificaron los modelos.

2. **Datos de prueba:** El proyecto necesita datos para funcionar. Puedes crearlos manualmente o usar el script proporcionado.

3. **Actividad 8 (actualización masiva):** El prefijo está definido en la vista como `pref = "A"`. Puedes cambiarlo según tus datos.

4. **Actividad 10 (F expressions):** Los valores `min_precio=10` y `descuento=2` están hardcodeados en la vista.

5. **Actividad 9 (eliminar):** Cambia el ID en la URL según las entradas que tengas en tu BD.

---

## 📧 ENTREGA

- **Fecha límite:** Sábado 14 de febrero 23:59:00
- **Asunto:** Reforzamiento 03 – Nombre Apellidos
- **Archivo:** apellidoPaterno_nombre_reforzamiento_03.pdf
- **Correo:** docente.cerseu.unmsm@gmail.com
- **IMPORTANTE:** Adjuntar link del repositorio en GitHub

---

## 👨‍💻 AUTOR

**Proyecto:** Cinema NAP - Reforzamiento 03  
**Programa:** Especialización en Python - Módulo II  
**Universidad:** UNMSM - Facultad de Ingeniería de Sistemas e Informática

---

¡Éxito con tu reforzamiento! 🚀
