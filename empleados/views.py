"""
MÓDULO: views.py
DESCRIPCIÓN: Contiene las vistas (controladores) de la aplicación de gestión de empleados.
             Maneja la lógica de captura y visualización de datos de empleados.

NOTA: Los empleados se almacenan en memoria durante la sesión. 
      En producción, se deberían guardar en una base de datos.

AUTOR: [Tu nombre]
FECHA: 2026-03-22
"""

from django.shortcuts import render, redirect
from django.http import HttpResponse

# ============================================================================
# ALMACENAMIENTO TEMPORAL DE EMPLEADOS
# ============================================================================
# Lista global que simula una base de datos en memoria
# LIMITACIÓN: Los datos se perderán cuando se reinicie el servidor
# MEJORA FUTURA: Reemplazar por una base de datos (ej: SQLite, PostgreSQL)
empleados_lista = []


# ============================================================================
# VISTA: index (Página Principal)
# ============================================================================
def index(request):
    """
    Vista principal de la aplicación.
    
    RESPONSABILIDADES:
    - Mostrar el formulario para capturar nuevos empleados
    - Mostrar el listado de todos los empleados registrados
    - Mostrar mensaje de confirmación después de guardar
    
    PARÁMETROS:
        request: Objeto HttpRequest de Django que contiene datos de la solicitud
    
    RETORNA:
        HttpResponse con la página HTML renderizada
    
    LÓGICA:
    1. Recupera el mensaje de la sesión (si existe) y lo elimina
    2. Prepara el contexto con los empleados y el mensaje
    3. Renderiza el template 'index.html' con el contexto
    
    NOTA TÉCNICA: request.session.pop() extrae el valor y lo elimina 
                  (evita que se repita el mensaje)
    """
    # Obtener el mensaje de la sesión (si existe) y eliminarlo
    # El segundo parámetro (None) es el valor por defecto si no existe
    mensaje = request.session.pop('mensaje', None)
    
    # Preparar datos para enviar al template
    contexto = {
        'empleados': empleados_lista,  # Lista de empleados a mostrar
        'mensaje': mensaje,             # Mensaje de confirmación (si existe)
    }
    
    # Renderizar el template HTML con los datos
    return render(request, 'empleados/index.html', contexto)


# ============================================================================
# VISTA: guardar_empleado (Procesar Formulario)
# ============================================================================
def guardar_empleado(request):
    """
    Vista que procesa el formulario de captura de empleados.
    
    RESPONSABILIDADES:
    - Validar que el método de solicitud sea POST
    - Extraer los datos del formulario
    - Validar que los campos requeridos no estén vacíos
    - Agregar el empleado a la lista
    - Mostrar mensaje de confirmación
    
    PARÁMETROS:
        request: Objeto HttpRequest que contiene los datos del formulario
    
    RETORNA:
        HttpResponseRedirect a la vista 'index'
    
    SEGURIDAD:
    - El template usa {% csrf_token %} para proteger contra ataques CSRF
    - request.POST.get() evita errores si la clave no existe
    
    FLUJO:
    1. Verifica que el método sea POST (envío de formulario)
    2. Extrae los datos: id, nombre, salario
    3. Valida que todos los campos tengan valor (no estén vacíos)
    4. Crea un diccionario con los datos del empleado
    5. Agrega el empleado a la lista global
    6. Guarda un mensaje en la sesión
    7. Redirige a la página principal para mostrar el nuevo empleado
    """
    
    # Verificar que la solicitud es un POST (envío de formulario)
    if request.method == 'POST':
        # Extraer datos del formulario
        # Usar .get() para evitar KeyError si la clave no existe
        id_empleado = request.POST.get('id')
        nombre = request.POST.get('nombre')
        salario = request.POST.get('salario')
        
        # ====================================================================
        # VALIDACIÓN DE DATOS
        # ====================================================================
        # Verificar que todos los campos tengan valor
        # En producción, se recomienda validación más robusta
        if id_empleado and nombre and salario:
            
            # Crear diccionario con los datos del empleado
            # Estructura: {'id': '...', 'nombre': '...', 'salario': '...'}
            empleado = {
                'id': id_empleado,
                'nombre': nombre,
                'salario': salario,
            }
            
            # Agregar el empleado a la lista global
            empleados_lista.append(empleado)
            
            # Guardar mensaje en la sesión para mostrarlo en la siguiente página
            # Los datos de sesión persisten durante la navegación del usuario
            request.session['mensaje'] = 'Registro almacenado'
        
        # Redirigir a la página principal (independientemente del resultado)
        # La redirección evita que se reenv­íe el formulario si el usuario
        # actualiza la página (esto es una buena práctica web)
        return redirect('index')
    
    # Si no es POST, simplemente redirigir a la página principal
    # (Esta rama nunca debería ejecutarse en uso normal)
    return redirect('index')
