"""
MÓDULO: urls.py (Aplicación 'empleados')
DESCRIPCIÓN: Define las rutas URL de la aplicación de gestión de empleados.
             Mapea URLs a sus correspondientes vistas (funciones de controlador).

RUTAS DISPONIBLES:
- ''          → vista index (página principal)
- 'guardar/'  → vista guardar_empleado (procesar formulario)

AUTOR: [Tu nombre]
FECHA: 2026-03-22
"""

from django.urls import path
from . import views

# ============================================================================
# DEFINICIÓN DE RUTAS (URL PATTERNS)
# ============================================================================
# Cada tupla en urlpatterns mapea una ruta URL a una vista
# Formato: path('ruta/', vista, name='nombre_de_ruta')
#   - 'ruta/': La parte de la URL después del dominio
#   - vista: Función que manejará esta ruta
#   - name: Identificador único para referenciar esta ruta en templates

urlpatterns = [
    # RUTA: Página principal (raíz de la aplicación)
    # URL: http://127.0.0.1:8000/
    # VISTA: index (mostrar formulario y listado)
    # MÉTODO: GET, POST
    path('', views.index, name='index'),
    
    # RUTA: Guardar empleado
    # URL: http://127.0.0.1:8000/guardar/
    # VISTA: guardar_empleado (procesar datos del formulario)
    # MÉTODO: POST (recibe datos del formulario HTML)
    # NOTA: Usamos name='guardar_empleado' para referenciarlo en templates
    #       con {% url 'guardar_empleado' %}
    path('guardar/', views.guardar_empleado, name='guardar_empleado'),
]
