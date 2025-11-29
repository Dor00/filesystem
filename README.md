Por:    
    Dorian Garcia    
    Fredy Hoyos    

            

# 📁 Sistema de Archivos Virtual con Visualización

Un sistema de archivos virtual implementado en Python que simula un sistema de archivos completo con permisos, rutas absolutas/relativas y visualización en tiempo real del árbol de directorios.

## 🌟 Características Principales

### 🗂️ Funcionalidades del Sistema de Archivos
- **Estructura jerárquica** completa con directorios y archivos
- **Soporte de permisos** UNIX-style (r: lectura, w: escritura, x: ejecución)
- **Rutas absolutas y relativas** (`/ruta/absoluta`, `../ruta/relativa`)
- **Navegación completa** con comandos familiares
- **Persistencia** en formato JSON
- **Manejo de errores** robusto con mensajes descriptivos

### 📊 Visualización en Tiempo Real
- **Árbol interactivo** que se actualiza automáticamente
- **Metadata completa** para cada nodo
- **Estadísticas** de archivos y directorios
- **Timestamps** de cada operación
- **Formato visual** con emojis y caracteres Unicode

## 🚀 Instalación y Configuración

### Prerrequisitos
```bash
# Python 3.6 o superior
python --version

# No se requieren dependencias externas para la versión básica
```

### Instalación Rápida
1. Clona o descarga el proyecto
2. Navega al directorio del proyecto
3. Ejecuta:
```bash
python filesystem_visual.py
```

### Instalación Avanzada (Visualización Gráfica)
Para visualizaciones gráficas con Graphviz:

```bash
# Instalar Graphviz en el sistema
# Windows: Descargar desde https://graphviz.org/download/
# Ubuntu/Debian: sudo apt-get install graphviz
# macOS: brew install graphviz

# Instalar binding de Python
pip install graphviz
```

## 📋 Comandos Disponibles

### Comandos Básicos
| Comando | Sintaxis | Descripción |
|---------|----------|-------------|
| `mkdir` | `mkdir <ruta>` | Crear directorio |
| `touch` | `touch <archivo> [contenido]` | Crear archivo con contenido opcional |
| `ls` | `ls [ruta]` | Listar contenido del directorio |
| `cd` | `cd <ruta>` | Cambiar directorio actual |
| `cat` | `cat <archivo>` | Mostrar contenido de archivo |
| `pwd` | `pwd` | Mostrar ruta actual |
| `chmod` | `chmod <permisos> <ruta>` | Cambiar permisos |

### Comandos Avanzados
| Comando | Descripción |
|---------|-------------|
| `tree` | Mostrar visualización completa del árbol |
| `save` | Guardar sistema en archivo JSON |
| `load` | Cargar sistema desde archivo JSON |
| `exit` | Salir del programa |

## 🎯 Ejemplos de Uso

### Creación Básica de Estructura
```bash
# Crear estructura de proyecto
mkdir proyecto
cd proyecto
mkdir src
mkdir docs
mkdir tests

# Crear archivos
touch src/main.py "print('Hola Mundo')"
touch README.md "# Mi Proyecto"
touch requirements.txt "requests==2.28.0"

# Ver estructura
tree
```

### Trabajo con Permisos
```bash
# Crear archivo protegido
touch config.txt "datos sensibles"
chmod r config.txt  # Solo lectura

# Intentar modificar (fallará)
touch config.txt "nuevos datos"  # Error: permiso denegado

# Dar permisos de escritura
chmod rw config.txt
touch config.txt "datos actualizados"  # Ahora funciona
```

### Navegación con Rutas
```bash
# Rutas absolutas
cd /proyecto/src
ls /proyecto/docs

# Rutas relativas
cd ..  # Subir un nivel
cd ./tests  # Directorio actual
cd ../docs  # Directorio hermano

# Listar directorio padre
ls ..
```

## 📊 Estructura de Datos

### Nodo de Directorio
```python
{
    "type": "dir",
    "perms": "rwx",  # lectura, escritura, ejecución
    "children": {
        # Diccionario de archivos/subdirectorios
    }
}
```

### Nodo de Archivo
```python
{
    "type": "file", 
    "perms": "rw",   # lectura, escritura
    "content": "contenido del archivo"
}
```

## 🔒 Sistema de Permisos

### Tipos de Permisos
- **r (Read)**: Lectura de contenido/listado
- **w (Write)**: Modificación/creación/eliminación
- **x (Execute)**: Navegación/ejecución (solo directorios)

### Comportamiento por Tipo

#### Para Directorios:
| Permiso | Operaciones Permitidas |
|---------|-----------------------|
| `r` | `ls` - Listar contenido |
| `w` | `mkdir`, `touch` - Crear elementos |
| `x` | `cd` - Navegar al directorio |

#### Para Archivos:
| Permiso | Operaciones Permitidas |
|---------|-----------------------|
| `r` | `cat` - Leer contenido |
| `w` | `touch` - Modificar contenido |

## 💾 Persistencia

### Archivo de Guardado
- **Nombre**: `fs_adv.json`
- **Formato**: JSON legible
- **Contenido**: Estructura completa del sistema de archivos

### Ejemplo de Uso
```bash
# Guardar estado actual
save

# Cargar estado previo  
load

# El sistema persiste entre sesiones
```

## 🎨 Visualización del Árbol

### Características Visuales
- **Estructura jerárquica** con conectores Unicode
- **Iconos diferenciados**: 📂 directorios, 📄 archivos
- **Metadata en tiempo real**: permisos, tamaño, contenido
- **Estadísticas automáticas**: conteo de items
- **Ruta actual** destacada
- **Timestamp** de cada operación

### Ejemplo de Visualización
```
🌳 VISUALIZACIÓN DEL SISTEMA DE ARCHIVOS - Operación: mkdir src
📅 Timestamp: 2024-01-15 10:30:45
🔢 Versión: 5
================================================================================
📁 DIRECTORIO ACTUAL: /proyecto
📊 OPERACIÓN: mkdir src

📂 ROOT/
   │ Tipo: directorio
   │ Permisos: rwx
   │ Hijos: 1
└── 📂 proyecto/
        │ Tipo: directorio  
        │ Permisos: rwx
        │ Hijos: 1
        └── 📂 src/
                │ Tipo: directorio
                │ Permisos: rwx
                │ Hijos: 0
                │ Ruta: /proyecto/src

📈 ESTADÍSTICAS:
   📂 Directorios: 3
   📄 Archivos: 0
   📦 Total: 3 items
================================================================================
```

## 🛠️ Estructura del Código

### Clases Principales
- **`AdvancedFileSystem`**: Clase principal del sistema
- **Métodos principales**:
  - `_get_node_from_path()`: Navegación de rutas
  - `_generate_tree_visualization()`: Visualización
  - Comandos de usuario (`mkdir`, `touch`, `ls`, etc.)

### Arquitectura
```
AdvancedFileSystem/
├── __init__() - Inicialización
├── Métodos privados (_get_node_from_path, _get_parent_and_name)
├── Comandos públicos (mkdir, touch, ls, cd, etc.)
├── Visualización (_generate_tree_visualization)
└── Persistencia (save, load)
```

## 🐛 Solución de Problemas

### Error Comunes

#### "Permiso denegado"
```bash
# Solución: Verificar permisos con ls
ls -l
# Dar permisos necesarios
chmod rwx directorio
```

#### "Ruta no encontrada"
```bash
# Verificar ruta existe
ls /ruta/padre
# Usar rutas absolutas si es necesario
cd /ruta/absoluta
```

#### Error de Graphviz
```bash
# Si usas la versión gráfica y falla:
# 1. Verificar instalación de Graphviz
dot -V
# 2. La versión en texto funciona sin Graphviz
```

### Debugging
- Usa `tree` frecuentemente para ver el estado actual
- Verifica permisos con `ls` antes de operaciones
- Usa rutas absolutas (`/`) para evitar confusiones

## 📈 Casos de Uso

### Educativo
- Enseñanza de sistemas de archivos
- Práctica de permisos UNIX
- Demostración de estructuras de árbol

### Desarrollo
- Prototipado de estructuras de proyecto
- Pruebas de scripts de despliegue
- Simulación de entornos de archivos

### Testing
- Pruebas de algoritmos de búsqueda
- Validación de rutas y permisos
- Simulación de casos edge

## 🔄 Flujo de Trabajo Recomendado

1. **Planificación**: Diseñar estructura con `tree` inicial
2. **Construcción**: Crear directorios y archivos
3. **Permisos**: Configurar accesos con `chmod`
4. **Verificación**: Validar con `ls` y `cat`
5. **Persistencia**: Guardar con `save` regularmente

## 🤝 Contribuciones

### Mejoras Futuras
- [ ] Implementar `rm` y `rmdir`
- [ ] Soporte para enlaces simbólicos
- [ ] Búsqueda de archivos (`find`)
- [ ] Copia y movimiento de archivos
- [ ] Historial de comandos
- [ ] Autocompletado de rutas

### Reportar Issues
1. Describe el comando y operación exacta
2. Incluye el output de `tree` relevante
3. Especifica tu entorno (OS, Python version)




