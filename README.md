# 📋 Aplicación de Gestión de Empleados - Django

## 📝 Descripción General

Esta es una aplicación web desarrollada con Django que permite capturar y visualizar datos de empleados. 
La aplicación muestra un formulario para registrar nuevos empleados (ID, Nombre, Salario) y un listado 
de todos los empleados registrados durante la sesión.

**NOTA IMPORTANTE:** Los datos se almacenan en memoria (lista de Python) durante la sesión. 
Cuando se reinicia el servidor, los datos se pierden. En producción, se debe usar una base de datos.

---

## 🏗️ Estructura del Proyecto

```
empleados_proyecto/          # Carpeta raíz del proyecto Django
│
├── empleados_proyecto/       # Configuración principal del proyecto
│   ├── settings.py          # Configuración de Django
│   ├── urls.py              # Rutas principales del proyecto
│   └── manage.py            # Herramienta de gestión de Django
│
├── empleados/               # Aplicación Django de gestión de empleados
│   ├── views.py             # Vistas (controladores) de la aplicación
│   ├── urls.py              # Rutas específicas de la aplicación
│   ├── templates/           # Plantillas HTML
│   │   └── empleados/
│   │       └── index.html   # Template principal (formulario + listado)
│   └── ...
│
├── .venv/                   # Entorno virtual de Python
└── manage.py               # Script de gestión del proyecto
```

---

## 🔧 Configuración e Instalación

### 1. **Requisitos Previos**
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### 2. **Crear y Activar el Entorno Virtual**
```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. **Instalar Django**
```bash
pip install django
```

### 4. **Ejecutar Migraciones** (Crear la base de datos)
```bash
python manage.py migrate
```

### 5. **Iniciar el Servidor**
```bash
python manage.py runserver
```

El servidor estará disponible en: **http://127.0.0.1:8000/**

---

## 📁 Archivos Principales y Explicación

### **1. views.py** - Lógica de la Aplicación

**Archivo:** `empleados/views.py`

Este archivo contiene dos vistas principales:

#### **Vista: `index(request)`**
- **Propósito:** Mostrar la página principal con el formulario y listado de empleados
- **Método HTTP:** GET
- **Funcionalidad:**
  - Extrae el mensaje de la sesión (si existe)
  - Prepara el contexto con los datos
  - Renderiza el template `index.html`

#### **Vista: `guardar_empleado(request)`**
- **Propósito:** Procesar el formulario y guardar el nuevo empleado
- **Método HTTP:** POST
- **Funcionalidad:**
  1. Verifica que sea una solicitud POST
  2. Extrae los datos del formulario (id, nombre, salario)
  3. Valida que los campos no estén vacíos
  4. Crea un diccionario con los datos
  5. Agrega el empleado a la lista global
  6. Guarda un mensaje en la sesión
  7. Redirige a la página principal

**Almacenamiento:** Global `empleados_lista = []`
```python
empleados_lista = []  # Lista que simula una base de datos en memoria
```

---

### **2. urls.py** - Rutas de la Aplicación

**Archivo:** `empleados/urls.py`

Define las rutas URL de la aplicación:

| URL | Vista | GET/POST | Descripción |
|-----|-------|----------|-------------|
| `/` | `index` | GET | Mostrar formulario y listado |
| `/guardar/` | `guardar_empleado` | POST | Procesar formulario y guardar |

**Ejemplo de uso en templates:**
```html
{% url 'guardar_empleado' %}  <!-- Genera: /guardar/ -->
```

---

### **3. index.html** - Interfaz de Usuario

**Archivo:** `empleados/templates/empleados/index.html`

Template HTML que contiene:

#### **Componentes:**
1. **Encabezado** - Título y estilos CSS
2. **Mensaje de Confirmación** - Se muestra después de guardar (condicional)
3. **Formulario** - Para capturar datos de empleados
4. **Tabla Dinámica** - Muestra todos los empleados registrados

#### **Elementos del Formulario:**
- Campo ID (texto)
- Campo Nombre (texto)
- Campo Salario (número con decimales)
- Botón Guardar

#### **Seguridad:**
- **{% csrf_token %}** - Protección contra ataques CSRF (obligatorio en Django)

#### **Variables Django en el Template:**
```html
{{ mensaje }}           <!-- Muestra el mensaje de confirmación -->
{% if mensaje %}        <!-- Condicional: si existe el mensaje -->
{% for empleado in empleados %}  <!-- Bucle sobre la lista de empleados -->
{{ empleado.id }}       <!-- Acceder a propiedades del diccionario -->
```

---

## 🚀 Flujo de Funcionamiento

### **Flujo de Captura de Datos:**

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Usuario abre http://127.0.0.1:8000/                     │
└─────────────────────┬───────────────────────────────────────┘
                      │ GET request
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ 2. Vista index() se ejecuta                                │
│    - Extrae mensaje de sesión                              │
│    - Prepara contexto con empleados_lista                  │
│    - Renderiza index.html                                  │
└─────────────────────┬───────────────────────────────────────┘
                      │ Retorna HTML
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ 3. Navegador carga la página con formulario y listado      │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      │ Usuario completa el formulario
                      │ y hace clic en "Guardar Empleado"
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ 4. Formulario se envía via POST a /guardar/               │
└─────────────────────┬───────────────────────────────────────┘
                      │ POST request
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ 5. Vista guardar_empleado() se ejecuta                      │
│    - Valida datos                                           │
│    - Agrega empleado a empleados_lista                      │
│    - Guarda mensaje "Registro almacenado" en sesión        │
│    - Redirige a index                                       │
└─────────────────────┬───────────────────────────────────────┘
                      │ Redirect
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ 6. Vista index() se ejecuta nuevamente                      │
│    - Ahora el nuevo empleado está en empleados_lista        │
│    - Muestra mensaje de confirmación                        │
└─────────────────────┬───────────────────────────────────────┘
                      │ Retorna HTML actualizado
                      ▼
┌─────────────────────────────────────────────────────────────┐
│ 7. Página se actualiza mostrando:                           │
│    - Mensaje "✓ Registro almacenado"                        │
│    - Nuevo empleado en el listado de la tabla               │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Estructura de Datos

### **Empleado (Diccionario)**
```python
empleado = {
    'id': '001',           # Identificador único del empleado
    'nombre': 'Juan Pérez', # Nombre completo
    'salario': '2500.50'    # Salario (almacenado como string)
}
```

### **Lista de Empleados**
```python
empleados_lista = [
    {'id': '001', 'nombre': 'Juan Pérez', 'salario': '2500.50'},
    {'id': '002', 'nombre': 'María García', 'salario': '3000.00'},
    {'id': '003', 'nombre': 'Carlos López', 'salario': '2800.75'},
]
```

---

## 🔐 Conceptos de Seguridad

### **1. CSRF Token**
```html
{% csrf_token %}
```
- Protege contra ataques Cross-Site Request Forgery
- Es **obligatorio** en todos los formularios POST en Django
- Django genera un token único para cada sesión

### **2. POST vs GET**
- **GET:** Para solicitar datos (visible en URL) - Usar para leer
- **POST:** Para enviar datos (no visible en URL) - Usar para crear/modificar

### **3. Validación de Datos**
```python
if id_empleado and nombre and salario:  # Verifica que no estén vacíos
```

---

## 🔄 Ciclo de Vida de la Sesión

```
┌──────────────────────────────────────────────────────────┐
│ 1. Usuario inicia navegador                             │
│    → Se crea una sesión en Django                        │
└──────────────────────┬─────────────────────────────────┘
                       │
┌──────────────────────▼─────────────────────────────────┐
│ 2. Usuario agrega empleados                             │
│    → empleados_lista se llena de datos                  │
└──────────────────────┬─────────────────────────────────┘
                       │
┌──────────────────────▼─────────────────────────────────┐
│ 3. Usuario navega por la aplicación                     │
│    → empleados_lista persiste en memoria                │
└──────────────────────┬─────────────────────────────────┘
                       │
┌──────────────────────▼─────────────────────────────────┐
│ 4. Se reinicia el servidor o se cierra navegador        │
│    → empleados_lista se reinicia (se pierden datos)     │
└──────────────────────────────────────────────────────────┘
```

---

## 🐛 Potenciales Mejoras Futuras

### **Corto Plazo:**
1. ✅ Validación más robusta de datos
2. ✅ Editar y eliminar empleados
3. ✅ Búsqueda y filtrado de empleados

### **Mediano Plazo:**
1. 🔒 Autenticación de usuarios
2. 🗄️ Base de datos (SQLite, PostgreSQL)
3. 📱 Interfaz responsiva mejorada

### **Largo Plazo:**
1. 📊 Reportes y estadísticas
2. 📁 Importar/exportar datos (CSV, Excel)
3. 🔔 Notificaciones y alertas
4. 📐 API REST

---

## 📖 Referencias Django

### **Conceptos Utilizados:**
- **Views (Vistas):** Funciones que procesan solicitudes HTTP
- **Templates:** Archivos HTML con lógica dinámica
- **URL Routing:** Mapeo de URLs a vistas
- **Sessions:** Almacenamiento de datos por usuario
- **CSRF Protection:** Seguridad contra ataques web

### **Documentation útil:**
- [Django Official Docs](https://docs.djangoproject.com/)
- [Django Views](https://docs.djangoproject.com/en/stable/topics/http/views/)
- [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/)
- [Django Forms](https://docs.djangoproject.com/en/stable/topics/forms/)

---

## ❓ Preguntas Frecuentes

### **P: ¿Dónde se guardan los datos?**
R: En la lista `empleados_lista` en memoria. Se pierden al reiniciar el servidor.

### **P: ¿Cómo conectar una base de datos?**
R: Modificar `settings.py` y crear modelos Django en `models.py`.

### **P: ¿Por qué se necesita {% csrf_token %}?**
R: Es una protección de seguridad obligatoria en Django contra ataques CSRF.

### **P: ¿Cómo agregar estilos CSS externos?**
R: Crear carpeta `static/css/` y referenciar en `{% static %}`

---

## 📞 Soporte

Si encuentras problemas o tienes preguntas sobre el código, revisa:
1. Los comentarios detallados en cada archivo
2. La documentación oficial de Django
3. Los archivos de configuración en este proyecto

---

**Última actualización:** 22 de Marzo de 2026
