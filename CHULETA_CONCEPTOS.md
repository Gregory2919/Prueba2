# 📚 CHULETA DE CONCEPTOS DJANGO

## HTTP y Métodos

```
GET  → Pedir datos (seguro, visible en URL)
POST → Enviar datos (no visible, mueve datos)
PUT  → Actualizar recurso
DELETE → Eliminar recurso
```

**En Django:**
```python
def mi_vista(request):
    if request.method == 'GET':
        # Mostrar formulario
        pass
    elif request.method == 'POST':
        # Procesar formulario
        pass
```

---

## Request Object (request)

```python
request.GET          # Datos de URL: /?id=1&name=Juan
request.POST         # Datos de formulario (POST)
request.user         # Usuario logueado
request.session      # Datos de sesión
request.FILES        # Archivos subidos
request.method       # 'GET', 'POST', etc
request.path         # /empleados/guardar/
request.META         # Info del servidor
```

---

## Response Objects

```python
# Renderizar template
render(request, 'template.html', {'datos': datos})

# Redirigir a otra URL
redirect('nombre_ruta')
redirect('/empleados/')
redirect('http://google.com')

# Response simple
HttpResponse('Texto plano')
JsonResponse({'clave': 'valor'})
```

---

## Sesiones (request.session)

```python
# Guardar en sesión
request.session['mensaje'] = 'Hola'
request.session['usuario_id'] = 123

# Leer de sesión
mensaje = request.session.get('mensaje')
mensaje = request.session['mensaje']  # Error si no existe

# Leer y eliminar (pop)
mensaje = request.session.pop('mensaje')  # Retorna None si no existe

# Eliminar
del request.session['mensaje']

# Limpiar todo
request.session.flush()
```

---

## Django Template Language (DTL)

### Variables
```html
{{ variable }}              <!-- Mostrar variable -->
{{ empleado.nombre }}       <!-- Acceder propiedad -->
{{ empleado.0 }}            <!-- Acceder índice de lista -->
{{ valor|default:"vacío" }} <!-- Valor por defecto -->
{{ texto|upper }}           <!-- Filtros -->
```

### Condicionales
```html
{% if condicion %}
    ...
{% elif otra_condicion %}
    ...
{% else %}
    ...
{% endif %}

<!-- Operadores -->
{% if x > 5 %}
{% if nombre == "Juan" %}
{% if lista %}              <!-- True si tiene elementos -->
{% if not valor %}          <!-- Negación -->
```

### Bucles
```html
{% for item in lista %}
    {{ item }}              <!-- Elemento actual -->
    {{ forloop.counter }}   <!-- 1, 2, 3, ... -->
    {{ forloop.counter0 }}  <!-- 0, 1, 2, ... -->
    {{ forloop.first }}     <!-- True si es primero -->
    {{ forloop.last }}      <!-- True si es último -->
{% endfor %}

{% empty %}
    <!-- Se muestra si la lista está vacía -->
{% endempty %}
```

### URLs dinámicas
```html
<!-- Generar URL desde nombre de ruta -->
{% url 'nombre_ruta' %}
{% url 'guardar_empleado' %}

<!-- Con parámetros -->
{% url 'detalle' id=empleado.id %}
```

### Seguridad
```html
<!-- Token CSRF (obligatorio en POST) -->
{% csrf_token %}

<!-- Escaping automático -->
{{ texto }}  <!-- Convierte <, >, etc a entidades HTML -->
{{ texto|safe }}  <!-- NO escapear (cuidado con XSS) -->
```

### Comentarios
```html
{# Comentario de una línea #}

{% comment %}
    Comentario de
    varias líneas
{% endcomment %}
```

---

## URLs y Rutas

### Estructura urls.py
```python
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('guardar/', views.guardar_empleado, name='guardar_empleado'),
    
    # Con parámetro
    path('detalle/<int:id>/', views.detalle_empleado, name='detalle'),
    path('detalle/<str:nombre>/', views.detalle_empleado, name='detalle'),
]
```

### Tipos de parámetros
```
<int:id>    → /5/
<str:nombre>    → /juan/
<slug:slug> → /mi-articulo/
<uuid:id>   → /123e4567-e89b-12d3-a456-426614174000/
```

### En vistas
```python
def detalle(request, id):
    print(id)  # Valor del parámetro
```

---

## Vistas (Views)

### Vista basada en función (FBV)
```python
from django.shortcuts import render, redirect

def mi_vista(request):
    # ... lógica ...
    return render(request, 'template.html', contexto)
```

### Estructura básica
```python
def index(request):
    # 1. Procesar datos
    datos = request.GET.get('busqueda', '')
    
    # 2. Preparar contexto
    contexto = {
        'titulo': 'Mi Página',
        'items': lista_items,
        'datos': datos,
    }
    
    # 3. Renderizar template
    return render(request, 'index.html', contexto)
```

### Patrones comunes
```python
# Obtener datos seguros
valor = request.GET.get('clave', 'default')
valor = request.POST.get('clave')

# Validar método
if request.method == 'POST':
    # procesar
else:
    # mostrar formulario

# Guardar en sesión
request.session['clave'] = 'valor'

# Redirigir
return redirect('nombre_ruta')
return redirect('nombre_ruta', param=valor)
```

---

## Diccionarios (Estructuras de Datos)

### Crear
```python
empleado = {
    'id': '001',
    'nombre': 'Juan',
    'salario': 2500.50
}

# Diccionario vacío
diccionario = {}
```

### Acceder
```python
print(empleado['nombre'])  # 'Juan'
print(empleado.get('nombre'))  # 'Juan'
print(empleado.get('email', 'no existe'))  # 'no existe'
```

### Modificar
```python
empleado['nombre'] = 'Carlos'  # Cambiar valor
empleado['email'] = 'carlos@email.com'  # Agregar
del empleado['salario']  # Eliminar

empleado.update({'telefono': '123456'})  # Actualizar múltiples
```

### Iterar
```python
for clave, valor in empleado.items():
    print(f"{clave}: {valor}")

for clave in empleado:  # Solo claves
    print(clave)
    
for valor in empleado.values():  # Solo valores
    print(valor)
```

---

## Listas (Arrays)

### Crear
```python
numeros = [1, 2, 3, 4, 5]
nombres = ['Juan', 'María', 'Carlos']
lista_vacia = []
```

### Acceder
```python
nombres[0]   # 'Juan'
nombres[-1]  # 'Carlos' (último)
nombres[1:3] # ['María', 'Carlos']
```

### Modificar
```python
nombres[0] = 'Carlos'  # Cambiar
nombres.append('Ana')  # Agregar al final
nombres.insert(0, 'Diego')  # Insertar en posición
nombres.remove('María')  # Eliminar por valor
nombres.pop(0)  # Eliminar por índice
```

### Iterar
```python
for nombre in nombres:
    print(nombre)

for i, nombre in enumerate(nombres):
    print(f"{i}: {nombre}")  # 0: Juan, 1: María...
```

### Operaciones útiles
```python
len(nombres)  # Cantidad de elementos
'Juan' in nombres  # Buscar
nombres.count('Juan')  # Contar ocurrencias
nombres.sort()  # Ordenar
nombres.reverse()  # Invertir orden

# Comprensión de listas
pares = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
```

---

## Condicionales (if)

```python
if condicion:
    # código
elif otra_condicion:
    # código
else:
    # código

# Ternario
resultado = valor_si_true if condicion else valor_si_false
x = 'adulto' if edad >= 18 else 'menor'

# Valores falsy en Python
if not []:        # True (lista vacía es falsy)
if not None:      # True
if not 0:         # True
if not "":        # True (string vacío es falsy)
if not False:     # True
if [1, 2]:        # True (lista con elementos es truthy)
```

---

## Bucles (for, while)

### For
```python
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

for item in lista:
    print(item)

for i, item in enumerate(lista):  # Con índice
    print(f"{i}: {item}")

# Comprensión de listas
cuadrados = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]
```

### While
```python
contador = 0
while contador < 5:
    print(contador)
    contador += 1
```

---

## Strings

```python
nombre = "Juan"
edad = 25

# Concatenación
mensaje = "Mi nombre es " + nombre  # Antigua forma
mensaje = f"Mi nombre es {nombre} y tengo {edad} años"  # f-string
mensaje = "Mi nombre es {} y tengo {} años".format(nombre, edad)  # format()

# Métodos útiles
nombre.upper()    # "JUAN"
nombre.lower()    # "juan"
nombre.strip()    # Quitar espacios
nombre.replace('u', 'o')  # "Joan"
nombre.split(',')  # Dividir por coma
','.join(['a', 'b', 'c'])  # "a,b,c"
'Juan' in "Mi nombre es Juan"  # True
```

---

## Funciones

```python
def saludar(nombre):
    """Función que saluda"""
    return f"Hola {nombre}"

# Parámetros por defecto
def presentar(nombre, ciudad="Madrid"):
    return f"{nombre} es de {ciudad}"

# Argumentos variables
def sumar(*numeros):
    return sum(numeros)

sumar(1, 2, 3)  # 6

# Parámetros nombrados
def crear_empleado(id, nombre, salario=0):
    return {'id': id, 'nombre': nombre, 'salario': salario}

crear_empleado(1, 'Juan', salario=2500)
```

---

## Decoradores (básico)

```python
from django.http import HttpResponseForbidden

def requerir_post(vista):
    def wrapper(request, *args, **kwargs):
        if request.method != 'POST':
            return HttpResponseForbidden()
        return vista(request, *args, **kwargs)
    return wrapper

@requerir_post
def guardar(request):
    # Solo acepta POST
    pass
```

---

## Django - Cosas Importantes

### CSRF (Cross-Site Request Forgery)
```html
{% csrf_token %}  <!-- Obligatorio en formularios POST -->
```

### Templates
```python
# Renderizar
render(request, 'template.html', {'contexto': datos})

# Los templates pueden estar en:
# - app/templates/app/template.html
# - templates/template.html
```

### Sesiones
```python
request.session['clave'] = 'valor'  # Guardar
request.session.pop('clave')  # Obtener y eliminar
```

### Static Files (CSS, JS, imágenes)
```html
{% load static %}
<link rel="stylesheet" href="{% static 'css/estilos.css' %}">
```

### Comentarios de Seguridad
```python
# SIEMPRE validar entrada de usuario
# NUNCA confiar en datos del cliente
# USAR ORM de Django (previene SQL injection)
# USAR templates (previene XSS attacks)
```

---

**Última referencia:** 22 de Marzo de 2026

Ver también: `README.md`, `NOTAS_TECNICAS.md`, `GUIA_RAPIDA.md`
