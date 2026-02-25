"""
Script para poblar la base de datos con datos de ejemplo
Ejecutar desde el shell de Django: python manage.py shell < script_datos_ejemplo.py
"""

from django.utils import timezone
from datetime import timedelta
from pelicula.models import Pelicula
from funcion.models import Funcion
from entrada.models import Entrada
from snackcompra.models import Snackcompra

print("🎬 Iniciando carga de datos de ejemplo...")

# Limpiar datos existentes (opcional)
print("⚠️ Limpiando datos anteriores...")
Snackcompra.objects.all().delete()
Entrada.objects.all().delete()
Funcion.objects.all().delete()
Pelicula.objects.all().delete()

# ==========================================
# CREAR PELÍCULAS
# ==========================================
print("\n📽️ Creando películas...")

peliculas_data = [
    {"titulo": "Avatar", "genero": "Acción", "clasificacion": "PG-13", "duracion_min": 162},
    {"titulo": "The Avengers", "genero": "Acción", "clasificacion": "PG-13", "duracion_min": 143},
    {"titulo": "Spider-Man", "genero": "Acción", "clasificacion": "PG-13", "duracion_min": 121},
    {"titulo": "Iron Man", "genero": "Acción", "clasificacion": "PG-13", "duracion_min": 126},
    {"titulo": "Batman", "genero": "Acción", "clasificacion": "PG-13", "duracion_min": 152},
    {"titulo": "Superman", "genero": "Acción", "clasificacion": "PG", "duracion_min": 143},
    {"titulo": "Titanic", "genero": "Drama", "clasificacion": "PG-13", "duracion_min": 195},
    {"titulo": "The Godfather", "genero": "Drama", "clasificacion": "R", "duracion_min": 175},
    {"titulo": "Inception", "genero": "Ciencia Ficción", "clasificacion": "PG-13", "duracion_min": 148},
    {"titulo": "Interstellar", "genero": "Ciencia Ficción", "clasificacion": "PG-13", "duracion_min": 169},
    {"titulo": "The Matrix", "genero": "Ciencia Ficción", "clasificacion": "R", "duracion_min": 136},
    {"titulo": "Toy Story", "genero": "Animación", "clasificacion": "G", "duracion_min": 81},
    {"titulo": "Finding Nemo", "genero": "Animación", "clasificacion": "G", "duracion_min": 100},
    {"titulo": "The Lion King", "genero": "Animación", "clasificacion": "G", "duracion_min": 88},
    {"titulo": "Frozen", "genero": "Animación", "clasificacion": "PG", "duracion_min": 102},
]

peliculas = []
for data in peliculas_data:
    pelicula = Pelicula.objects.create(**data)
    peliculas.append(pelicula)
    print(f"  ✓ Creada: {pelicula.titulo}")

print(f"✅ {len(peliculas)} películas creadas")

# ==========================================
# CREAR FUNCIONES
# ==========================================
print("\n🎞️ Creando funciones...")

funciones = []
for i, pelicula in enumerate(peliculas[:10]):  # Solo las primeras 10
    # Crear 2 funciones por película
    for j in range(2):
        fecha_hora = timezone.now() + timedelta(days=i, hours=j*3)
        estado = True if j == 0 else False
        precio = 15 + (i * 2)
        
        funcion = Funcion.objects.create(
            pelicula=pelicula,
            fecha_hora=fecha_hora,
            estado=estado,
            precio=precio
        )
        funciones.append(funcion)
        print(f"  ✓ Función para {pelicula.titulo}: {fecha_hora.strftime('%d/%m/%Y %H:%M')} - {'Activa' if estado else 'Inactiva'}")

print(f"✅ {len(funciones)} funciones creadas")

# ==========================================
# CREAR ENTRADAS
# ==========================================
print("\n🎫 Creando entradas...")

entradas = []
for i, funcion in enumerate(funciones[:10]):  # Solo las primeras 10 funciones
    codigo = f"E{str(i+1).zfill(3)}"
    asiento = i + 1
    vendido = True if i % 2 == 0 else False
    fecha_venta = timezone.now().date() - timedelta(days=i)
    
    entrada = Entrada.objects.create(
        codigo=codigo,
        asiento=asiento,
        vendido=vendido,
        fecha_venta=fecha_venta,
        funcion=funcion
    )
    entradas.append(entrada)
    print(f"  ✓ Entrada {codigo}: Asiento {asiento} - {'Vendida' if vendido else 'Disponible'}")

print(f"✅ {len(entradas)} entradas creadas")

# ==========================================
# CREAR SNACKS
# ==========================================
print("\n🍿 Creando snacks...")

snacks_data = [
    {"producto": "Combo Familiar", "cantidad": 3, "precio_unitario": 25},
    {"producto": "Combo Duo", "cantidad": 2, "precio_unitario": 18},
    {"producto": "Combo Individual", "cantidad": 1, "precio_unitario": 12},
    {"producto": "Canchita Grande", "cantidad": 1, "precio_unitario": 15},
    {"producto": "Canchita Mediana", "cantidad": 1, "precio_unitario": 10},
    {"producto": "Canchita Pequeña", "cantidad": 1, "precio_unitario": 7},
    {"producto": "Refresco Grande", "cantidad": 1, "precio_unitario": 8},
    {"producto": "Refresco Mediano", "cantidad": 1, "precio_unitario": 6},
    {"producto": "Chocolate", "cantidad": 2, "precio_unitario": 5},
    {"producto": "Caramelos", "cantidad": 3, "precio_unitario": 3},
]

snacks = []
for i, data in enumerate(snacks_data):
    if i < len(entradas):
        snack = Snackcompra.objects.create(
            producto=data["producto"],
            cantidad=data["cantidad"],
            precio_unitario=data["precio_unitario"],
            entrada=entradas[i]
        )
        snacks.append(snack)
        print(f"  ✓ Snack: {snack.producto} - S/ {snack.precio_unitario}")

print(f"✅ {len(snacks)} snacks creados")

# ==========================================
# RESUMEN
# ==========================================
print("\n" + "="*60)
print("✅ ¡DATOS DE EJEMPLO CARGADOS EXITOSAMENTE!")
print("="*60)
print(f"📽️ Películas:  {Pelicula.objects.count()}")
print(f"🎞️ Funciones:  {Funcion.objects.count()}")
print(f"🎫 Entradas:   {Entrada.objects.count()}")
print(f"🍿 Snacks:     {Snackcompra.objects.count()}")
print("="*60)
print("\n🚀 ¡Ahora puedes probar todas las URLs del reforzamiento!")
print("   👉 Inicia el servidor: python manage.py runserver")
print("   👉 Accede a: http://127.0.0.1:8000/peliculas/\n")
