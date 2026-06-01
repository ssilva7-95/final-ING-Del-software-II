# Sistema de Inventario Tecnológico

Este es un prototipo funcional para la gestión y administración de productos tecnológicos (Hardware, Software, Redes, Otros), diseñado bajo un enfoque académico y construido utilizando el framework de desarrollo web **Django 5.x** e integrado con la biblioteca **django-jazzmin** para proporcionar un panel de administración profesional, moderno e interactivo.

## Tecnologías Utilizadas

- **Lenguaje:** Python 3.10+
- **Framework Web:** Django 5.x
- **Diseño del Panel Admin:** Django Jazzmin (basado en AdminLTE 3 y Bootstrap 4)
- **Base de Datos:** SQLite (Entorno de pruebas y desarrollo)
- **Control de Versiones:** Git

## Instrucciones de Instalación y Ejecución

### Prerrequisitos
Asegúrate de tener instalado Python 3.10 o superior en tu sistema.

### 1. Clonar el repositorio (o posicionarse en la carpeta raíz)
```bash
cd inventario_project
```

### 2. Configurar el Entorno Virtual
Crea y activa un entorno virtual para aislar las dependencias del proyecto:
**En Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```
**En Linux/macOS:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instalar Dependencias
Instala los paquetes necesarios definidos en `requirements.txt`:
```bash
pip install -r requirements.txt
```

### 4. Ejecutar Migraciones
Crea y aplica el esquema de la base de datos:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear un Superusuario (Administrador)
Crea una cuenta para acceder al panel de administración:
```bash
python manage.py createsuperuser
```
*(Para pruebas locales rápidas, ya se ha preconfigurado un usuario administrador: **Usuario:** `admin` | **Contraseña:** `admin1234`)*

### 6. Ejecutar las Pruebas Unitarias
Valida la integridad de la base de datos y la aplicación:
```bash
python manage.py test
```

### 7. Levantar el Servidor de Desarrollo
Inicia el servidor local:
```bash
python manage.py runserver
```
Accede a la interfaz de administración moderna en: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Estructura del Proyecto

- `inventario_project/settings.py`: Configuración global, registro de apps y customización visual de `django-jazzmin`.
- `inventario/models.py`: Definición del modelo de datos `Producto` con sus respectivas validaciones y restricciones.
- `inventario/admin.py`: Configuración del CRUD en el administrador con filtros y motores de búsqueda.
- `inventario/tests.py`: Pruebas de integración y unitarias para asegurar la calidad de la información registrada.
