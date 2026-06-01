# 📦 Sistema de Inventario Tecnológico

Este proyecto es un prototipo funcional desarrollado en **Django 5.x** junto con **django-jazzmin** para el panel de administración, y una interfaz de consulta pública moderna y atractiva para el usuario final. Admite carga de imágenes, estadísticas en tiempo real, búsqueda inteligente y filtrado por categorías.

---

## 🛠️ Tecnologías y Requisitos

*   **Lenguaje:** Python 3.10 o superior (Recomendado Python 3.11 / 3.12 / 3.13)
*   **Framework Web:** Django 5.x
*   **Gestor de Base de Datos:** SQLite (integrado)
*   **Procesamiento de Imágenes:** Pillow (instalado en el entorno virtual)
*   **Diseño Visual:** Django Jazzmin (Bootstrap 4 & AdminLTE 3) y HTML5/CSS3 moderno para la vista pública.

---

## 🚀 Guía Completa de Instalación y Ejecución

Sigue estos pasos detallados para configurar y correr el proyecto en tu máquina local.

### Paso 1: Abrir la Terminal
Abre tu consola de comandos (PowerShell, CMD, Bash o la terminal integrada de VS Code) y asegúrate de estar posicionado en la carpeta principal del proyecto:
```bash
cd "C:\Users\PC\Desktop\final ING Del software  II"
```

### Paso 2: Crear el Entorno Virtual (`.venv`)
Crea un entorno de Python aislado para que las dependencias no entren en conflicto con otros proyectos de tu PC:
*   **En Windows (PowerShell/CMD):**
    ```bash
    python -m venv .venv
    ```
*   **En macOS/Linux:**
    ```bash
    python3 -m venv .venv
    ```

### Paso 3: Activar el Entorno Virtual
Es **obligatorio** activar el entorno virtual antes de instalar o correr cualquier comando de Django.
*   **En Windows (PowerShell):**
    ```powershell
    .\.venv\Scripts\Activate.ps1
    ```
    *(Si tienes problemas de políticas de ejecución de scripts en Windows, puedes correr en tu PowerShell el comando `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process` y luego volver a intentar activar).*
*   **En Windows (CMD / Consola de Comandos):**
    ```cmd
    .\.venv\Scripts\activate.bat
    ```
*   **En macOS/Linux:**
    ```bash
    source .venv/bin/activate
    ```

**💡 ¿Cómo sé si está activo?**
Verás el prefijo `(.venv)` al inicio de la línea de comandos en tu terminal.

### Paso 4: Instalar las Dependencias
Con el entorno virtual activo, instala Django, Jazzmin y Pillow:
```bash
pip install -r requirements.txt
```

### Paso 5: Crear y Aplicar Migraciones (Base de Datos)
Genera la base de datos local SQLite y crea las tablas correspondientes a los modelos:
```bash
# 1. Entrar a la carpeta del proyecto Django
cd inventario_project

# 2. Generar archivos de migración
python manage.py makemigrations

# 3. Construir las tablas en la base de datos
python manage.py migrate
```

### Paso 6: Crear el Superusuario (Administrador)
Para poder ingresar al panel de administración y cargar productos con imágenes, debes crear un usuario administrador:
```bash
python manage.py createsuperuser
```
Sigue las instrucciones en la pantalla para ingresar un nombre de usuario, correo y contraseña.

> **🔑 Credenciales de pruebas pre-creadas:**
> El sistema ya tiene preconfigurado un usuario administrador para pruebas rápidas:
> *   **Usuario:** `admin`
> *   **Contraseña:** `admin1234`

### Paso 7: Ejecutar las Pruebas Unitarias (Opcional)
Puedes comprobar que todos los modelos e integridad de datos funcionen correctamente corriendo la suite de pruebas:
```bash
python manage.py test
```

### Paso 8: Iniciar el Servidor de Desarrollo
Para arrancar el sitio web y ver la página en acción, corre:
```bash
python manage.py runserver
```

---

## 🌐 Direcciones de Acceso

Una vez iniciado el servidor (`python manage.py runserver`), puedes acceder a las siguientes URLs en tu navegador web:

1.  **Panel Público del Usuario Final:**
    *   **URL:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
    *   **Qué hace:** Permite al usuario final ver el catálogo de productos con sus imágenes, realizar búsquedas por nombre o código, y filtrar los productos por categoría con un diseño visual interactivo, estadísticas en tiempo real y moderno.
2.  **Panel de Administración (CRUD para el Admin):**
    *   **URL:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)
    *   **Qué hace:** Permite al Administrador registrar nuevos productos (con opción de subir foto), editarlos, eliminarlos y auditar el stock completo con el diseño de django-jazzmin.

---

## ❌ Solución de Errores Comunes

### Error: `ModuleNotFoundError: No module named 'django'` o `Couldn't import Django`
*   **Causa:** Estás ejecutando el proyecto con el intérprete de Python global del sistema, en lugar del Python del entorno virtual (`.venv`), o no has activado el entorno.
*   **Solución en Terminal:** Asegúrate de que el prefijo `(.venv)` aparece en tu terminal antes de escribir `python manage.py runserver`. Si no aparece, ejecuta el comando de activación del **Paso 3**.
*   **Solución en VS Code:**
    1.  Presiona las teclas `Ctrl + Shift + P`.
    2.  Escribe y selecciona `Python: Select Interpreter`.
    3.  Escoge el intérprete de Python que se encuentra en la ruta del entorno virtual (`.\.venv\Scripts\python.exe`).
