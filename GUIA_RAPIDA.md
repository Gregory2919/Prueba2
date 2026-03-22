# 🚀 GUÍA RÁPIDA DE REFERENCIA - GESTIÓN DE EMPLEADOS

## ⚡ Comandos Rápidos

```bash
# Iniciar servidor
python manage.py runserver

# Entrar a consola de Django
python manage.py shell

# Hacer migraciones
python manage.py makemigrations
python manage.py migrate

# Crear admin
python manage.py createsuperuser
```

---

## 📍 Rutas de Archivos Importantes

| Archivo | Propósito | Modificar Para |
|---------|-----------|-----------------|
| `empleados/views.py` | Lógica de la aplicación | Agregar funcionalidad |
| `empleados/urls.py` | Mapeo de rutas | Agregar nuevas URLs |
| `empleados/templates/empleados/index.html` | Interfaz del usuario | Cambiar diseño/campos |
| `empleados_proyecto/settings.py` | Configuración de Django | Bases de datos, apps, etc |

---

## 🔍 Puntos Clave en el Código

### **En views.py**
```python
# Validar que los campos tengan valores
if id_empleado and nombre and salario:

# Crear diccionario con datos
empleado = {'id': '...', 'nombre': '...', 'salario': '...'}

# Agregar a la lista
empleados_lista.append(empleado)

# Guardar mensaje en sesión
request.session['mensaje'] = 'Registro almacenado'

# Redirigir (patrón POST-REDIRECT-GET)
return redirect('index')
```

### **En index.html**
```html
<!-- Token de seguridad obligatorio -->
{% csrf_token %}

<!-- Condicional -->
{% if mensaje %}

<!-- Bucle sobre datos -->
{% for empleado in empleados %}
  {{ empleado.nombre }}  <!-- Acceder a propiedades -->
{% endfor %}
```

---

## 🐛 Debugging Rápido

```python
# En views.py para ver qué hay en request
print(request.POST)
print(request.POST.get('nombre'))

# Ver la lista completa de empleados
print(empleados_lista)

# Ver estructura de empleado
print(empleados_lista[0] if empleados_lista else "Vacío")
```

---

## 📝 Tareas Comunes de Mantenimiento

### **Tarea: Agregar un nuevo campo de entrada**

1. **Template (index.html):**
   ```html
   <div class="form-group">
       <label for="telefono">Teléfono:</label>
       <input type="text" id="telefono" name="telefono" required>
   </div>
   ```

2. **Vista (views.py):**
   ```python
   telefono = request.POST.get('telefono')
   
   if id_empleado and nombre and salario and telefono:
       empleado = {
           'id': id_empleado,
           'nombre': nombre,
           'salario': salario,
           'telefono': telefono,  # Nuevo
       }
   ```

3. **Tabla (index.html):**
   ```html
   <th>Teléfono</th>
   <td>{{ empleado.telefono }}</td>
   ```

---

### **Tarea: Cambiar el color del formulario**

En `index.html`, sección `<style>`:
```css
/* Cambiar color del botón */
button {
    background-color: #28a745;  /* Verde en lugar de azul */
}

button:hover {
    background-color: #218838;
}
```

---

### **Tarea: Agregar validación de email**

```html
<div class="form-group">
    <label for="email">Email:</label>
    <input type="email" id="email" name="email" required>
</div>
```

---

## 🔒 Checklist de Seguridad

- [ ] ¿Los formularios tienen `{% csrf_token %}`?
- [ ] ¿Se valida entrada en el backend (no solo frontend)?
- [ ] ¿Se usa `.get()` para acceder a datos?
- [ ] ¿Se está usando POST para crear datos?
- [ ] ¿Se sanitiza salida en templates?

---

## 📊 Estructura de Datos Actual

```python
empleados_lista = [
    {
        'id': '001',
        'nombre': 'Juan Pérez',
        'salario': '2500.50'
    },
    {
        'id': '002',
        'nombre': 'María García',
        'salario': '3000.00'
    }
]
```

**Nota:** Estos son diccionarios Python, no objetos de BD.

---

## 🔄 Flujo de Solicitud Típico

```
GET /                    → Vista index() → Template (GET)
POST /guardar/          → Vista guardar_empleado() → validar → agregar → sesión → Redirect
GET / (después POST)    → Vista index() → mostrar mensaje + listado
```

---

## 💾 Dónde se Guardan los Datos

**Actual:** En la variable `empleados_lista` en memoria  
**Ubicación en código:** `empleados/views.py` línea ~5  
**Duración:** Mientras esté corriendo el servidor  
**Límite:** Hasta que se reinicie o error de falta de memoria

---

## 📚 Variables Disponibles en Template

| Variable | Tipo | Descripción |
|----------|------|------------|
| `empleados` | Lista | Todos los empleados |
| `mensaje` | String | Mensaje de confirmación |

**Acceso en template:**
```html
{{ empleado.id }}      <!-- Acceder a propiedades del diccionario -->
{{ mensaje }}           <!-- Mostrar mensaje -->
```

---

## ✅ Testing Manual Básico

### Test 1: Crear Empleado
1. Abrir http://127.0.0.1:8000/
2. Llenar formulario con: ID=001, Nombre=Test, Salario=1000
3. Click "Guardar Empleado"
4. ✓ Debe aparecer mensaje "Registro almacenado"
5. ✓ Empleado debe aparecer en tabla

### Test 2: Múltiples Empleados
1. Agregar 3 empleados diferentes
2. ✓ Todos deben aparecer en tabla
3. ✓ Mensaje debe aparecer cada vez

### Test 3: Campos Vacíos
1. Dejar campo en blanco
2. Click "Guardar"
3. ✓ Navegador debe mostrar error "required"
4. ✓ Empleado NO debe agregarse

### Test 4: Reiniciar Servidor
1. Agregar empleado
2. Ctrl+C en terminal
3. Reiniciar: `python manage.py runserver`
4. ✓ Lista debe estar vacía (comportamiento esperado)

---

## 🎯 Próximos Pasos Recomendados

1. **Fácil:** Cambiar estilos CSS
2. **Fácil:** Agregar más campos
3. **Medio:** Agregar búsqueda/filtrado
4. **Medio:** Agregar edición de empleados
5. **Difícil:** Implementar base de datos
6. **Difícil:** Agregar autenticación de usuarios

---

## 📞 Debugging Común

**P: "No aparece el empleado en la tabla"**  
R: Verifica que `empleados_lista` se esté llenando  
```python
print(f"Empleados en lista: {empleados_lista}")
```

**P: "El formulario no se envía"**  
R: Chequea:
- ¿Tiene `method="POST"`?
- ¿Tiene `{% csrf_token %}`?
- ¿Los inputs tienen `name` attribute?

**P: "Los datos desaparecen al recargar"**  
R: Es normal. Están en memoria, no en BD. Ver NOTAS_TECNICAS.md para migración a BD.

---

**Última actualización:** 22 de Marzo de 2026

Para más detalles, ver: `README.md` y `NOTAS_TECNICAS.md`
