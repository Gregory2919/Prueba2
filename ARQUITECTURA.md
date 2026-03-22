# 🏗️ ARQUITECTURA DEL PROYECTO

## Flujo de la Aplicación

```
┌─────────────────────────────────────────────────────────────────────┐
│                         NAVEGADOR DEL USUARIO                       │
└─────────────────────────────────────┬───────────────────────────────┘
                                      │
                    HTTP REQUEST / RESPONSE
                                      │
         ┌────────────────────────────┴────────────────────────────┐
         │                                                          │
    GET /                                                    POST /guardar/
    (página principal)                              (guardar nuevo empleado)
         │                                                          │
         ▼                                                          ▼
┌────────────────────────────────┐                 ┌────────────────────────────────┐
│   URLs (empleados/urls.py)     │                 │   URLs (empleados/urls.py)     │
│   path('', views.index, ...)   │                 │ path('guardar/', views....)    │
└────────────────┬───────────────┘                 └────────────────┬───────────────┘
                 │                                                  │
                 ▼                                                  ▼
┌────────────────────────────────┐                 ┌────────────────────────────────┐
│  VIEWS (empleados/views.py)    │                 │  VIEWS (empleados/views.py)    │
│                                │                 │                                │
│  def index(request):           │                 │  def guardar_empleado:         │
│  • Obtener mensaje sesión      │                 │  • Extraer datos POST          │
│  • Obtener lista empleados     │                 │  • Validar campos              │
│  • Renderizar template         │                 │  • Agregar a empleados_lista   │
│                                │                 │  • Guardar mensaje sesión      │
│                                │                 │  • Redirigir a index           │
└────────────────┬───────────────┘                 └────────────────┬───────────────┘
                 │                                                  │
                 │ contexto = {                                     │
                 │   'empleados': [...],                            │ return
                 │   'mensaje': '...'                               │ redirect('index')
                 │ }                                                │
                 │                                                  │
                 ▼                                                  ▼
┌────────────────────────────────┐                 ┌────────────────────────────────┐
│  TEMPLATE (index.html)         │                 │     SESIÓN Django              │
│                                │                 │ request.session['mensaje']     │
│  • Mostrar formulario HTML     │                 │                                │
│  • Mostrar mensaje (si existe) │                 │  Se mantiene entre requests    │
│  • Mostrar tabla empleados     │                 │  Disponible en index()         │
└────────────────┬───────────────┘                 └────────────────┬───────────────┘
                 │                                                  │
                 │ HTML renderizado                                 │ Redirige a
                 │ con datos                                        │ GET /
                 ▼                                                  ▼
         HTML → Navigator ← GET /

         Page actualizada con
         • Mensaje de confirmación
         • Nuevo empleado en tabla
```

---

## Estructura de Carpetas Detallada

```
empleados_proyecto/
│
├── 📁 empleados/                          # APLICACIÓN DJANGO
│   ├── 📁 __pycache__/                    # Archivos compilados (ignorar)
│   ├── 📁 migrations/                     # Cambios de base de datos
│   │   └── __init__.py
│   ├── 📁 templates/                      # Plantillas HTML
│   │   └── 📁 empleados/
│   │       └── index.html                 # ◄ TEMPLATE PRINCIPAL
│   │
│   ├── __init__.py                        # Identificador de paquete Python
│   ├── admin.py                           # Administración Django (no usado aquí)
│   ├── apps.py                            # Configuración de la app
│   ├── models.py                          # Modelos BD (no usado, en mejora futura)
│   ├── tests.py                           # Tests (no usado)
│   ├── urls.py                            # ◄ RUTAS DE LA APP
│   └── views.py                           # ◄ LÓGICA DE LA APP
│
├── 📁 empleados_proyecto/                 # CONFIGURACIÓN PRINCIPAL
│   ├── __init__.py
│   ├── asgi.py                            # Servidor ASGI (producción)
│   ├── settings.py                        # ◄ CONFIGURACIÓN DJANGO
│   ├── urls.py                            # ◄ RUTAS PRINCIPALES
│   └── wsgi.py                            # Servidor WSGI (producción)
│
├── 📁 .venv/                              # Entorno virtual Python
│   ├── Scripts/                           # Ejecutables
│   │   ├── python.exe                     # Intérprete Python
│   │   ├── pip.exe                        # Gestor de paquetes
│   │   └── ...
│   ├── Lib/                               # Librerías instaladas
│   │   └── site-packages/
│   │       ├── django/                    # Django framework
│   │       └── ...
│   └── ...
│
├── 📋 README.md                           # ◄ DOCUMENTACIÓN PRINCIPAL
├── 📋 GUIA_RAPIDA.md                      # ◄ REFERENCIA RÁPIDA
├── 📋 NOTAS_TECNICAS.md                   # ◄ DETALLES TÉCNICOS
├── 📋 CHULETA_CONCEPTOS.md                # ◄ CONCEPTOS ÚTILES
├── 📋 ARQUITECTURA.md                     # Este archivo
│
├── manage.py                              # ◄ GESTIÓN DEL PROYECTO
└── db.sqlite3                             # Base de datos (si se crea)
```

---

## Archivos Clave para Mantenimiento

### 1️⃣ **views.py** - Lógica de Negocio
```
empleados/views.py
├── empleados_lista = []           # Almacenamiento
├── def index(request)             # Vista: mostrar página
└── def guardar_empleado(request)  # Vista: procesar formulario
```

**Responsabilidades:**
- ✓ Extraer datos de request
- ✓ Validar datos
- ✓ Guardar en memoria
- ✓ Manejo de sesiones
- ✓ Redireccionamiento

---

### 2️⃣ **urls.py** - Enrutamiento
```
empleados/urls.py
├── path('')              → index            (GET)
└── path('guardar/')      → guardar_empleado (POST)
```

**Responsabilidades:**
- ✓ Mapear URLs a vistas
- ✓ Definir nombres de rutas
- ✓ Pasar parámetros (si aplica)

---

### 3️⃣ **index.html** - Interfaz Usuario
```
empleados/templates/empleados/index.html
├── <style>               # Estilos CSS
├── Formulario           # Captura de datos
│   ├── Campo ID
│   ├── Campo Nombre
│   └── Campo Salario
└── Tabla                # Listado de empleados
    ├── Encabezados
    └── Fila por empleado
```

**Responsabilidades:**
- ✓ Mostrar formulario
- ✓ Mostrar mensaje (condicional)
- ✓ Mostrar tabla de datos
- ✓ Aplicar estilos CSS

---

### 4️⃣ **settings.py** - Configuración
```
empleados_proyecto/settings.py
├── INSTALLED_APPS       # 'empleados' agregado aquí
├── DEBUG = True
├── DATABASES
└── MIDDLEWARE
```

**Responsabilidades:**
- ✓ Registrar aplicaciones
- ✓ Configurar bases de datos
- ✓ Seguridad
- ✓ Middleware

---

## Flujo de Datos Detallado

### Evento: Usuario Abre http://127.0.0.1:8000/

```
1. NAVEGADOR solicita GET /
   ↓
2. Django URLRouter compara con patterns en urls.py
   ↓
3. Coincide con path('', views.index, name='index')
   ↓
4. Ejecuta: views.index(request)
   ├─ mensaje = request.session.pop('mensaje', None)
   ├─ empleados = empleados_lista  (lista global)
   └─ contexto = {'empleados': [...], 'mensaje': None}
   ↓
5. render(request, 'index.html', contexto)
   ├─ Django carga template
   ├─ Reemplaza {{ }} con valores de contexto
   └─ Renderiza HTML final
   ↓
6. HttpResponse con HTML
   ↓
7. Navegador recibe y muestra página
```

### Evento: Usuario Completa Formulario y Click "Guardar"

```
1. NAVEGADOR envía POST /guardar/
   Datos:
   ├─ id: "001"
   ├─ nombre: "Juan"
   └─ salario: "2500.50"
   ↓
2. Django URLRouter encuentra path('guardar/', ...)
   ↓
3. Ejecuta: views.guardar_empleado(request)
   ├─ id_empleado = request.POST.get('id')      → "001"
   ├─ nombre = request.POST.get('nombre')        → "Juan"
   ├─ salario = request.POST.get('salario')      → "2500.50"
   │
   ├─ if id_empleado and nombre and salario:   ✓ Todos tienen valor
   │  ├─ empleado = {'id': '001', ...}
   │  ├─ empleados_lista.append(empleado)       # Agregar
   │  └─ request.session['mensaje'] =           # Guardar en sesión
   │                 'Registro almacenado'
   │
   └─ return redirect('index')                  # Ir a GET /
   ↓
4. Navegador ejecuta GET / (automático en redirect)
   ↓
5. index(request) ejecuta nuevamente
   ├─ mensaje = request.session.pop('mensaje')  → "Registro almacenado"
   ├─ empleados = empleados_lista               → [{'id': '001', ...}]
   └─ contexto con mensaje y nuevo empleado
   ↓
6. Template renderiza HTML con:
   ├─ Mensaje: "✓ Registro almacenado"
   └─ Tabla con nuevo empleado
   ↓
7. Navegador muestra página actualizada
```

---

## Ciclo de Vida de una Solicitud

```
REQUEST INCOMING
    ↓
Django URL Router (urls.py)
    ├─ ¿Coincide con patrón?
    └─ Sí → Llamar vista
    ↓
VIEW EXECUTION (views.py)
    ├─ Procesar lógica
    ├─ Acceder datos
    ├─ Validar entrada
    └─ Guardar cambios
    ↓
RESPONSE GENERATION
    ├─ render() → HTML template
    ├─ redirect() → Redirect HTTP
    └─ HttpResponse() → Respuesta directa
    ↓
NAVEGADOR → MUESTRA PÁGINA
```

---

## Componentes de Seguridad

```
REQUEST ENTRY POINT
    ↓
Middleware CSRF Protection
    ├─ ¿Formulario POST sin CSRF token?
    └─ → 403 Forbidden (rechazar)
    ↓
VIEWS (views.py)
    ├─ request.POST.get() (acceso seguro)
    ├─ Validación de campos
    └─ Manejo de excepciones
    ↓
TEMPLATES (index.html)
    ├─ {{ }} → Escaping automático HTML
    ├─ {% csrf_token %} → Protección POST
    └─ {% url %} → URLs generadas dinámicamente
    ↓
RESPUESTA AL NAVEGADOR
```

---

## Diagrama de Estados

```
INICIO (Servidor corriendo)
    ↓
empleados_lista = []    (VACÍA)
    ↓
Usuario: GET / 
    → Página con formulario vacío
    ↓
Usuario: POST /guardar/ (ID=001, Nombre=Juan, Salario=2500)
    → Validación ✓
    → empleados_lista.append({...})
    → empleados_lista = [{'id': '001', ...}]    (1 ELEMENTO)
    → Redirect a GET /
    → Pagina muestra mensaje + tabla
    ↓
Usuario: POST /guardar/ (ID=002, Nombre=María, Salario=3000)
    → empleados_lista = [{'id': '001', ...}, {'id': '002', ...}]    (2 ELEMENTOS)
    ↓
... más empleados ...
    ↓
REINICIO SERVIDOR
    → empleados_lista = []    (VACÍA NUEVAMENTE)
    ↓
Usuario: GET /
    → Página con formulario (tabla vacía)
```

---

## Conexiones entre Archivos

```
settings.py
    ├─ 'empleados' en INSTALLED_APPS
    └─ configura middleware CSRF
    ↓
urls.py (proyecto)
    ├─ include('empleados.urls')
    └─ rutas principales
    ↓
urls.py (empleados)
    ├─ path('', ...) → views.index
    └─ path('guardar/', ...) → views.guardar_empleado
    ↓
views.py (empleados)
    ├─ empleados_lista global
    ├─ index → render('index.html')
    └─ guardar_empleado → redirect('index')
    ↓
index.html
    ├─ form action="{% url 'guardar_empleado' %}"
    ├─ {% csrf_token %}
    ├─ {% if mensaje %}
    └─ {% for empleado in empleados %}
```

---

## Eventos Principales

```
[Evento] ──────► [Lugar] ──────► [Acción] ──────► [Resultado]

GET / ─────────► urls.py ──────► Llamar index ───► Mostrar página

POST /guardar/ ─► urls.py ──────► Llamar guardar ─► Guardar datos

Recarga página ─► index ────────► Pop mensaje ───► Mostra confirmación

Reinicio ──────► views.py ──────► Reset lista ───► Datos perdidos
```

---

## Punto de Entrada (Entry Points)

```
PROYECTO DJANGO SE INICIA CON:
    python manage.py runserver

PROCESS:
    1. manage.py carga settings.py
    2. Carga middleware
    3. Carga URLconf (urls.py principal)
    4. Inicia servidor en http://127.0.0.1:8000

CUANDO LLEGA REQUEST:
    1. Pasa por middleware
    2. URLRouter busca coincidencia
    3. Ejecuta vista correspondiente
    4. Retorna response
```

---

## Performance y Escalabilidad

| Aspecto | Actual | Producción |
|---------|--------|-----------|
| Almacenamiento | Memoria (lista) | Base de datos |
| Usuarios | 1 | Múltiples |
| Persistencia | NO | SÍ |
| Velocidad | Rápida | Depende BD |
| Escalabilidad | Baja | Alta |
| Datos | Perdidos en reinicio | Permanentes |

---

**Última actualización:** 22 de Marzo de 2026

Para más detalles sobre conceptos específicos, ver: `CHULETA_CONCEPTOS.md`
