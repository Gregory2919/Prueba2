"""
NOTAS TÉCNICAS - GUÍA DE MANTENIMIENTO
================================================================================
Documento de referencia para programadores que mantienen este código.

PROPÓSITO: Explicar decisiones de diseño, patrones utilizados,
           y cómo extender la funcionalidad.

FECHA: 2026-03-22
================================================================================
"""

# ============================================================================
# 1. DECISIONES DE DISEÑO
# ============================================================================

"""
1.1 ALMACENAMIENTO EN MEMORIA
─────────────────────────────
DECISIÓN: Usar una lista global 'empleados_lista = []'

VENTAJAS:
  ✓ Muy simple para demostración educativa
  ✓ No requiere configuración de base de datos
  ✓ Rápido de implementar
  ✓ Fácil de entender para principiantes

DESVENTAJAS:
  ✗ Datos se pierden al reiniciar servidor
  ✗ No es escalable (problema con múltiples usuarios)
  ✗ No hay persistencia
  ✗ Consumo de memoria ilimitado

MEJORA FUTURA:
  → Reemplazar con modelo Django usando base de datos (SQLite/PostgreSQL)
  → Ver sección "MIGRACIÓN A BASE DE DATOS" más abajo
"""

# ============================================================================
# 2. PATRÓN MVC EN DJANGO
# ============================================================================

"""
El proyecto implementa el patrón MVC (Model-View-Controller):

  M - MODEL
  ─────────
  En este proyecto: diccionarios en memoria
  Futuro: modelos Django en models.py
  
  V - VIEW (Controlador en Django)
  ────────────────────────────────
  Archivo: empleados/views.py
  - Funciones que reciben HttpRequest
  - Procesan datos
  - Retornan HttpResponse
  
  T - TEMPLATE (Vista en Django)
  ──────────────────────────────
  Archivo: empleados/templates/empleados/index.html
  - HTML dinámico con Django Template Language
  - Genera la interfaz del usuario

FLUJO:
  URL. request → VIEW (lógica) → TEMPLATE (HTML) → response
"""

# ============================================================================
# 3. EXPLICACIÓN DEL CÓDIGO CLAVE
# ============================================================================

# 3.1 - Extracción de datos del formulario
# ══════════════════════════════════════════

"""
CÓDIGO:
  id_empleado = request.POST.get('id')

¿QUÉ PASA?
  1. request.POST: Diccionario con datos enviados por POST
  2. .get('id'): Extrae el valor de la clave 'id'
  3. Si 'id' no existe, retorna None (no genera error)
  
MÉTODO ALTERNATIVO (evitar):
  id_empleado = request.POST['id']  # ✗ Genera error KeyError si no existe
  
USO RECOMENDADO:
  .get() es seguro, siempre úsalo para acceder a datos no garantizados
"""

# 3.2 - Sesiones en Django
# ════════════════════════

"""
CÓDIGO:
  request.session['mensaje'] = 'Registro almacenado'
  mensaje = request.session.pop('mensaje', None)

¿QUÉ PASA?
  1. request.session es un diccionario que persiste entre solicitudes
  2. .pop() extrae el valor Y lo elimina (una sola vez)
  3. Se usa para mostrar mensajes una única vez

VENTAJA:
  ✓ El mensaje aparece solo después del redirect
  ✓ Si actualiza la página, el mensaje desaparece
  ✓ Patrón estándar en web (good UX)

ALTERNATIVA (menos recomendada):
  request.session.get('mensaje')  # No lo elimina, se repite
"""

# 3.3 - Redirección POST-REDIRECT-GET
# ────────────────────────────────────

"""
PATRÓN: POST-REDIRECT-GET (PRG)

¿QUÉ ES?
  1. Usuario envía formulario (POST) a /guardar/
  2. Vista guarda datos y redirige (GET) a /
  3. Navegador GET request a página principal

¿POR QUÉ?
  ✓ Evita re-envío de formulario si actualiza página
  ✓ Evita duplicados de datos
  ✓ Buena práctica web estándar
  ✓ Mejor experiencia de usuario

IMPLEMENTACIÓN EN CÓDIGO:
  return redirect('index')  # Redirige a GET /

ALTERNATIVA (no recomendada):
  return render(request, 'empleados/index.html', contexto)
  # Mantendría el formulario en POST, causaría advertencias
"""

# 3.4 - CSRF Token
# ════════════════

"""
CÓDIGO EN TEMPLATE:
  {% csrf_token %}  → Genera <input> oculto con token

¿QUÉ PROTEGE?
  × Ataques CSRF (Cross-Site Request Forgery)
  
  Ejemplo de ataque sin protección:
    1. Usuario logueado en banco.com
    2. Visita sitio malicioso.com
    3. malicioso.com envía request a banco.com
    4. Servidor cree que es el usuario
    5. Transferencia no autorizada ✗

CÓDIGO EN DJANGO:
  1. Template: envía token en input oculto
  2. View: Django valida automáticamente
  3. Si no hay token válido → Error 403 Forbidden

ES OBLIGATORIO en formularios POST en Django
"""

# ============================================================================
# 4. CÓMO AGREGAR NUEVAS CARACTERÍSTICAS
# ============================================================================

"""
CASO 1: Agregar un nuevo campo (Ej: Email del empleado)
─────────────────────────────────────────────────────

PASO 1 - Actualizar template (index.html)
  <div class="form-group">
      <label for="email">Email:</label>
      <input type="email" id="email" name="email" required>
  </div>

PASO 2 - Actualizar vista (views.py)
  email = request.POST.get('email')
  
  if id_empleado and nombre and salario and email:  # Agregar "email"
      empleado = {
          'id': id_empleado,
          'nombre': nombre,
          'salario': salario,
          'email': email,  # Agregar
      }

PASO 3 - Actualizar tabla (index.html)
  <th>Email</th>
  <td>{{ empleado.email }}</td>


CASO 2: Agregar nueva vista (por ejemplo, eliminar empleado)
────────────────────────────────────────────────────────

PASO 1 - Crear función en views.py
  def eliminar_empleado(request, id):
      # Buscar y eliminar
      for i, emp in enumerate(empleados_lista):
          if emp['id'] == id:
              empleados_lista.pop(i)
              break
      return redirect('index')

PASO 2 - Agregar ruta en urls.py
  path('eliminar/<str:id>/', views.eliminar_empleado, name='eliminar'),

PASO 3 - Agregar botón en template
  <a href="{% url 'eliminar' empleado.id %}">Eliminar</a>


CASO 3: Agregar filtrado/búsqueda
──────────────────────────────────

En views.py:
  def index(request):
      mensaje = request.session.pop('mensaje', None)
      busqueda = request.GET.get('busqueda', '')  # Nuevo
      
      # Filtrar empleados
      empleados_filtrados = [
          emp for emp in empleados_lista 
          if busqueda.lower() in emp['nombre'].lower()
      ]
      
      contexto = {
          'empleados': empleados_filtrados,
          'mensaje': mensaje,
          'busqueda': busqueda,  # Nuevo
      }
      return render(request, 'empleados/index.html', contexto)

En template:
  <input type="text" name="busqueda" value="{{ busqueda }}" placeholder="Buscar...">
"""

# ============================================================================
# 5. MIGRACIÓN A BASE DE DATOS (MEJORA IMPORTANTE)
# ============================================================================

"""
PASO 1 - Crear modelo en models.py
─────────────────────────────────

from django.db import models

class Empleado(models.Model):
    id_empleado = models.CharField(max_length=20, unique=True)
    nombre = models.CharField(max_length=100)
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        ordering = ['-id']
    
    def __str__(self):
        return self.nombre


PASO 2 - Crear y ejecutar migraciones
──────────────────────────────────

python manage.py makemigrations empleados
python manage.py migrate


PASO 3 - Actualizar views.py
──────────────────────────────

from .models import Empleado

def index(request):
    mensaje = request.session.pop('mensaje', None)
    empleados = Empleado.objects.all()  # Cambio importante
    
    contexto = {
        'empleados': empleados,
        'mensaje': mensaje,
    }
    return render(request, 'empleados/index.html', contexto)

def guardar_empleado(request):
    if request.method == 'POST':
        id_empleado = request.POST.get('id')
        nombre = request.POST.get('nombre')
        salario = request.POST.get('salario')
        
        if id_empleado and nombre and salario:
            # Crear en lugar de append
            Empleado.objects.create(
                id_empleado=id_empleado,
                nombre=nombre,
                salario=salario,
            )
            request.session['mensaje'] = 'Registro almacenado'
        
        return redirect('index')
    
    return redirect('index')


PASO 4 - El template NO cambia
──────────────────────────────
¡El template index.html permanece igual! 
Django maneja la iteración de objetos de la misma forma.

VENTAJAS:
  ✓ Datos persisten después de reiniciar
  ✓ Escalable a múltiples usuarios
  ✓ Transacciones seguras
  ✓ Validación a nivel de base de datos
  ✓ Reportes y análisis
"""

# ============================================================================
# 6. DEBUGGING Y SOLUCIÓN DE PROBLEMAS
# ============================================================================

"""
PROBLEMA 1: El formulario no se envía
──────────────────────────────────────
CHECKLIST:
  ✓ ¿El form tiene method="POST"?
  ✓ ¿El form tiene {% csrf_token %}?
  ✓ ¿Los inputs tienen attribute 'name'?
  ✓ ¿La URL en 'action' es correcta?
  ✓ ¿El servidor está corriendo?


PROBLEMA 2: Los datos no se guardan
────────────────────────────────────
DEBUG:
  print(request.POST)  # Ver qué datos llegan
  print(empleados_lista)  # Ver qué está guardado
  
COMANDOS:
  python manage.py shell
  >>> from empleados.views import empleados_lista
  >>> print(empleados_lista)


PROBLEMA 3: El mensaje no aparece
──────────────────────────────────
VERIFICAR:
  1. ¿Se está redirigiéndose correctamente?
  2. ¿request.session está habilitado en settings.py?
  3. ¿El template tiene {% if mensaje %}?


ACTIVAR DEBUG EN TEMPLATE:
  {{ empleados|length }}  # Ver cuántos hay
  {% debug %}  # Ver todas las variables disponibles
"""

# ============================================================================
# 7. COMANDOS ÚTILES DE DJANGO
# ============================================================================

"""
DESARROLLO:
  python manage.py runserver          # Iniciar servidor
  python manage.py # shell              # Consola interactiva
  python manage.py makemigrations      # Detectar cambios en modelos
  python manage.py migrate             # Aplicar cambios a BD
  python manage.py createsuperuser     # Crear admin

TESTING:
  python manage.py test                # Correr tests
  python manage.py test empleados      # Tests de app específica

UTILIDADES:
  python manage.py collectstatic       # Compilar archivos estáticos
  python manage.py dumpdata > bd.json  # Exportar datos
  python manage.py loaddata bd.json    # Importar datos
"""

# ============================================================================
# 8. BUENAS PRÁCTICAS
# ============================================================================

"""
SEGURIDAD:
  ✓ Siempre usar {% csrf_token %} en formularios
  ✓ Validar datos en backend (no solo frontend)
  ✓ Usar .get() para acceder a datos no garantizados
  ✓ Nunca confiar en entrada de usuario
  ✓ Usar parameterized queries si hay SQL

PERFORMANCE:
  ✓ Usar database queries optimizadas (select_related, prefetch_related)
  ✓ No cargar toda la BD en memoria
  ✓ Paginar listados grandes
  ✓ Usar indices en BD para búsquedas

CÓDIGO:
  ✓ Comentar código complejo
  ✓ Usar nombres de variables descriptivos
  ✓ DRY (Don't Repeat Yourself)
  ✓ Funciones pequeñas y enfocadas
  ✓ Consistencia en estilos

TESTING:
  ✓ Escribir tests para funcionalidad crítica
  ✓ Verificar casos límites (empty, muy largo, null)
  ✓ Probar con datos inválidos
  ✓ Validar flujos de usuario

DOCUMENTACIÓN:
  ✓ Comentar el "por qué", no el "qué"
  ✓ README actualizado
  ✓ Docstrings en funciones
  ✓ Documentar decisiones de diseño
"""

# ============================================================================
# 9. RECURSOS DE APRENDIZAJE
# ============================================================================

"""
DOCUMENTACIÓN:
  https://docs.djangoproject.com/en/6.0/
  
TÓPICOS IMPORTANTES:
  - Views: https://docs.djangoproject.com/en/stable/topics/http/views/
  - Templates: https://docs.djangoproject.com/en/stable/topics/templates/
  - Models: https://docs.djangoproject.com/en/stable/topics/db/models/
  - Forms: https://docs.djangoproject.com/en/stable/topics/forms/
  - Sessions: https://docs.djangoproject.com/en/stable/topics/http/sessions/
  - Security: https://docs.djangoproject.com/en/stable/topics/security/

LIBROS RECOMENDADOS:
  - "Two Scoops of Django" (Audrey & Danny Roy Greenfeld)
  - "Django for Beginners" (William Vincent)

PRÁCTICA:
  - Real Python Django Tutorials (realpython.com)
  - Django Project Official Tutorials (docs.djangoproject.com)
"""

# ============================================================================
# 10. ESTRUCTURA TÍPICA DE ARCHIVO VIEWS.PY ESCALABLE
# ============================================================================

"""
Para proyectos más grandes, organiza views.py así:

empleados/views.py:
  # Importaciones
  from django.shortcuts import render, redirect
  from django.http import HttpResponse, JsonResponse
  from .models import Empleado
  
  # ─────────────────────────────────────────
  # VISTAS DE LECTURA
  # ─────────────────────────────────────────
  
  def index(request):
      \"\"\"Listar todos los empleados\"\"\"
      ...
  
  def detalle_empleado(request, id):
      \"\"\"Mostrar detalle de empleado\"\"\"
      ...
  
  # ─────────────────────────────────────────
  # VISTAS DE CREACIÓN
  # ─────────────────────────────────────────
  
  def crear_empleado(request):
      \"\"\"Crear nuevo empleado\"\"\"
      ...
  
  # ─────────────────────────────────────────
  # VISTAS DE ACTUALIZACIÓN
  # ─────────────────────────────────────────
  
  def editar_empleado(request, id):
      \"\"\"Editar empleado existente\"\"\"
      ...
  
  # ─────────────────────────────────────────
  # VISTAS DE ELIMINACIÓN
  # ─────────────────────────────────────────
  
  def eliminar_empleado(request, id):
      \"\"\"Eliminar empleado\"\"\"
      ...
  
  # ─────────────────────────────────────────
  # FUNCIONES AUXILIARES
  # ─────────────────────────────────────────
  
  def validar_datos_empleado(data):
      \"\"\"Validar datos recibidos\"\"\"
      ...

Este patrón hace el código más mantenible y escalable.
"""

# ============================================================================
# FIN DEL DOCUMENTO
# ============================================================================
