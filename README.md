# Sistema Académico - Prototipo de Alta Fidelidad

## Descripción General
Sistema de gestión académica desarrollado en Python con interfaz gráfica usando Tkinter. Permite gestionar estudiantes, calificaciones, asistencia y generar boletines académicos.

## Características Principales
- **Gestión de Matrícula**: Registro de estudiantes
- **Calificaciones**: Registro y consulta de notas por materia
- **Asistencia**: Control de asistencia diaria
- **Boletines**: Generación de reportes académicos completos

## Arquitectura del Sistema

### Estructura de Archivos
```
prototipo_alta_fidelidad/
├── prototipo_alta.py    # Aplicación principal
├── db_gui.json         # Base de datos (generada automáticamente)
└── DOCUMENTACION.md    # Este archivo
```

### Base de Datos
El sistema utiliza un archivo JSON (`db_gui.json`) con la siguiente estructura:
```json
{
  "students": {
    "ID_estudiante": {
      "name": "Nombre completo",
      "grade": "Grado"
    }
  },
  "grades": {
    "ID_estudiante": {
      "materia": nota_numerica
    }
  },
  "attendance": {
    "ID_estudiante": {
      "fecha": "estado"
    }
  }
}
```

## Componentes del Sistema

### 1. Clase Principal `App`
**Propósito**: Ventana principal y controlador de navegación

**Métodos principales**:
- `__init__()`: Inicializa la aplicación y carga la base de datos
- `_create_widgets()`: Crea la interfaz de navegación y contenedores
- `show_frame(name)`: Cambia entre diferentes pantallas
- `show_matricula()`, `show_calificaciones()`, `show_asistencia()`, `show_boletin()`: Navegación específica

**Características**:
- Ventana de 900x600 píxeles (mínimo 700x500)
- Navegación por pestañas en la parte superior
- Carga automática de datos al iniciar

### 2. Pantalla de Inicio `HomeFrame`
**Propósito**: Pantalla de bienvenida con instrucciones básicas

**Funcionalidad**:
- Mensaje de bienvenida
- Instrucciones de navegación

### 3. Gestión de Matrícula `MatriculaFrame`
**Propósito**: Registro y visualización de estudiantes

**Campos de entrada**:
- ID del estudiante (único)
- Nombre completo
- Grado

**Funcionalidades**:
- `register()`: Registra nuevo estudiante con validaciones
- `load_students()`: Carga y muestra estudiantes registrados
- Tabla con todos los estudiantes registrados
- Validación de ID único

**Validaciones**:
- Todos los campos son obligatorios
- ID debe ser único en el sistema

### 4. Gestión de Calificaciones `CalificacionesFrame`
**Propósito**: Registro y consulta de notas académicas

**Secciones**:
1. **Registro de notas**:
   - ID del estudiante
   - Materia
   - Nota (0-5)

2. **Consulta de calificaciones**:
   - Búsqueda por ID de estudiante
   - Visualización en tabla

**Métodos principales**:
- `register_grade()`: Registra nueva calificación
- `show_grades()`: Muestra calificaciones de un estudiante

**Validaciones**:
- Estudiante debe estar registrado
- Nota debe ser numérica entre 0 y 5
- Confirmación para sobrescribir notas existentes

### 5. Control de Asistencia `AsistenciaFrame`
**Propósito**: Registro y seguimiento de asistencia

**Campos**:
- ID del estudiante
- Fecha (formato YYYY-MM-DD)
- Estado: P (Presente), A (Ausente), T (Tardanza)

**Funcionalidades**:
- `register_attendance()`: Registra asistencia diaria
- `load_attendances()`: Muestra últimas 10 asistencias registradas
- Confirmación para sobrescribir registros existentes

**Estados de asistencia**:
- **P**: Presente
- **A**: Ausente  
- **T**: Tardanza

### 6. Generación de Boletines `BoletinFrame`
**Propósito**: Crear reportes académicos completos

**Información incluida**:
- Datos del estudiante (nombre, grado)
- Calificaciones por materia
- Promedio general
- Porcentaje de asistencia
- Detalle de asistencias por fecha

**Método principal**:
- `generate()`: Genera boletín completo en formato texto

**Características del reporte**:
- Formato legible con emojis
- Cálculo automático de promedios
- Porcentaje de asistencia
- Ordenamiento alfabético de materias
- Ordenamiento cronológico de asistencias

## Funciones Utilitarias

### `load_db()`
- Carga datos desde `db_gui.json`
- Crea estructura por defecto si no existe el archivo
- Manejo de errores de lectura

### `save_db(db)`
- Guarda datos en `db_gui.json`
- Formato JSON con indentación
- Codificación UTF-8 para caracteres especiales

## Requisitos del Sistema

### Dependencias
```python
import tkinter as tk
from tkinter import ttk, messagebox
import json
from pathlib import Path
```

### Requisitos mínimos
- Python 3.6+
- Tkinter (incluido en Python estándar)
- Sistema operativo: Windows, macOS, Linux

## Instalación y Uso

### Instalación
1. Asegurar que Python esté instalado
2. Descargar `prototipo_alta.py`
3. Ejecutar: `python prototipo_alta.py`

### Uso básico
1. **Registrar estudiantes**: Ir a "Matrícula" → completar formulario → "Registrar"
2. **Agregar calificaciones**: Ir a "Calificaciones" → ingresar datos → "Registrar Nota"
3. **Registrar asistencia**: Ir a "Asistencia" → completar información → "Registrar Asistencia"
4. **Generar boletín**: Ir a "Boletín" → ingresar ID → "Generar"

## Características Técnicas

### Interfaz de Usuario
- **Framework**: Tkinter con ttk para widgets modernos
- **Diseño**: Navegación por pestañas
- **Responsive**: Ventana redimensionable
- **Fuentes**: Times New Roman (títulos), Segoe UI (formularios), Consolas (boletines)

### Gestión de Datos
- **Persistencia**: Archivo JSON local
- **Codificación**: UTF-8 para soporte internacional
- **Validaciones**: Entrada de datos en tiempo real
- **Confirmaciones**: Diálogos para acciones críticas

### Experiencia de Usuario
- **Navegación intuitiva**: Botones claros en la parte superior
- **Feedback visual**: Mensajes de confirmación y error
- **Limpieza automática**: Campos se limpian después de operaciones exitosas
- **Tablas interactivas**: Visualización clara de datos

## Limitaciones Conocidas

1. **Concurrencia**: No soporta múltiples usuarios simultáneos
2. **Backup**: No hay sistema automático de respaldo
3. **Validación de fechas**: Formato de fecha no se valida estrictamente
4. **Escalabilidad**: Diseñado para uso local con pocos estudiantes
5. **Seguridad**: No hay autenticación ni encriptación

## Posibles Mejoras

### Funcionalidades
- [ ] Sistema de usuarios y autenticación
- [ ] Backup automático de datos
- [ ] Exportación a PDF/Excel
- [ ] Validación avanzada de fechas
- [ ] Búsqueda y filtros avanzados
- [ ] Gráficos de rendimiento
- [ ] Notificaciones automáticas

### Técnicas
- [ ] Base de datos SQL
- [ ] API REST
- [ ] Interfaz web
- [ ] Aplicación móvil
- [ ] Sincronización en la nube
- [ ] Logs de auditoría

## Solución de Problemas

### Errores Comunes

**Error: "Estudiante no registrado"**
- Verificar que el ID existe en la sección Matrícula
- Revisar espacios en blanco o caracteres especiales

**Error: "Nota debe ser un número entre 0 y 5"**
- Usar punto decimal (no coma)
- Verificar que sea un número válido

**Archivo db_gui.json corrupto**
- Eliminar el archivo para reiniciar con datos limpios
- Verificar permisos de escritura en el directorio

### Mantenimiento
- **Backup regular**: Copiar `db_gui.json` periódicamente
- **Limpieza**: Eliminar registros antiguos manualmente si es necesario
- **Actualizaciones**: Verificar compatibilidad con nuevas versiones de Python

## Contacto y Soporte

Para reportar errores o sugerir mejoras, documentar:
1. Versión de Python utilizada
2. Sistema operativo
3. Pasos para reproducir el problema
4. Mensaje de error completo (si aplica)

---

**Versión**: 1.0  
**Fecha**: 2024  
**Autor**: Sistema Académico - Prototipo de Alta Fidelidad  
**Licencia**: Uso educativo