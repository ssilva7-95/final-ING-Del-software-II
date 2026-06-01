# EXAMEN PARCIAL: SISTEMA DE INVENTARIO TECNOLÓGICO

**Rol:** Senior Full Stack Developer & Profesor de Ingeniería de Software  
**Estructura:** Reporte Integral del Ciclo de Vida del Software (SDLC) y DevOps.

---

## Fase 1. Análisis (10 Puntos)

### Actores del Sistema
*   **Administrador**: Actor con control total sobre el catálogo de productos. Posee privilegios para registrar, editar la información técnica, definir precios, cambiar la categorización y dar de baja (eliminar) productos del inventario.
*   **Usuario Final**: Actor técnico u operativo enfocado en la consulta e inspección del inventario. Puede realizar búsquedas de productos, filtrar registros por sus categorías y consultar detalles como precio, código y descripción, pero no tiene permisos para alterar los datos.

### Requisitos Funcionales
1.  **RF-001 - Registro de Productos (Create)**: El sistema debe permitir al Administrador registrar nuevos productos tecnológicos ingresando un código único, nombre, categoría, precio, una descripción opcional y una imagen del activo.
2.  **RF-002 - Edición de Productos (Update)**: El sistema debe permitir al Administrador modificar cualquiera de los campos de un producto tecnológico ya registrado en la base de datos (incluyendo reemplazar o eliminar la imagen).
3.  **RF-003 - Eliminación de Productos (Delete)**: El sistema debe permitir al Administrador eliminar definitivamente un producto tecnológico del inventario.
4.  **RF-004 - Consulta de Productos (Read/Search)**: El sistema debe permitir a todos los actores buscar productos en el catálogo filtrando por código o por nombre de manera rápida.
5.  **RF-005 - Filtrado por Categoría (Filter)**: El sistema debe permitir clasificar y listar los productos tecnológicos filtrándolos según su categoría asignada (Hardware, Software, Redes, Otros).

---

## Fase 2. Diseño (15 Puntos)

### Modelo de Datos (Tabla: Producto)
El modelo relacional mapea la entidad `Producto` con los siguientes campos y tipos de datos:

```text
=========================================
               PRODUCTO
=========================================
[PK] id             : BigAutoField (Auto)
     codigo         : CharField(50) [Unique]
     nombre         : CharField(255)
     categoria      : ChoiceField (Hardware/Software/Redes/Otros)
     precio         : DecimalField(10, 2)
     descripcion    : TextField [Opcional]
     imagen         : ImageField [Opcional]
     fecha_creacion : DateTimeField [AutoNowAdd]
=========================================
```

### Arquitectura de la Aplicación
El flujo de comunicación se basa en el patrón arquitectónico **Modelo-Vista-Controlador (MVC / Django MVT)** y se describe a continuación:

```text
┌─────────────────┐        Petición HTTP        ┌─────────────────────────┐
│     Usuario     │ ──────────────────────────> │      Django Views       │
│  (Navegador/UI) │ <────────────────────────── │  (Controlador/Admin)    │
└─────────────────┘        Respuesta HTTP       └─────────────────────────┘
                                                             │
                                                             │ Consulta ORM
                                                             ▼
┌─────────────────┐        Operaciones SQL      ┌─────────────────────────┐
│  Base de Datos  │ <────────────────────────── │      Django Models      │
│    (SQLite)     │ ──────────────────────────> │       (Producto)        │
└─────────────────┘        Resultados SQL       └─────────────────────────┘
```

*   **Usuario (Navegador/UI)**: Interactúa con el panel de administración personalizado por Jazzmin o con la landing page pública. Envía acciones a través de peticiones HTTP.
*   **Django Views (Controlador/Admin)**: Recibe la petición, procesa la lógica del negocio, valida los permisos de seguridad de los actores y solicita información a la capa de datos.
*   **Django Models (Producto)**: Clase Python que actúa como un mapeador objeto-relacional (ORM) para encapsular la tabla `Producto`, evitando la escritura manual de código SQL.
*   **Base de Datos (SQLite)**: Almacena físicamente los registros en archivos locales para el entorno de desarrollo y pruebas.

---

## Fase 3. Implementación (Código Python/Django) (40 Puntos)

### 1. `models.py` (Ubicado en `inventario_project/inventario/models.py`)
```python
from django.db import models


class Producto(models.Model):
    """
    Modelo que representa un producto tecnológico en el inventario.
    """
    CATEGORIA_CHOICES = [
        ('Hardware', 'Hardware'),
        ('Software', 'Software'),
        ('Redes', 'Redes'),
        ('Otros', 'Otros'),
    ]

    codigo = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Código"
    )
    nombre = models.CharField(
        max_length=255,
        verbose_name="Nombre"
    )
    categoria = models.CharField(
        max_length=50,
        choices=CATEGORIA_CHOICES,
        verbose_name="Categoría"
    )
    precio = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Precio"
    )
    descripcion = models.TextField(
        blank=True,
        null=True,
        verbose_name="Descripción"
    )
    imagen = models.ImageField(
        upload_to='productos/',
        blank=True,
        null=True,
        verbose_name="Imagen del Producto"
    )
    fecha_creacion = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha de Creación"
    )

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
```

### 2. `admin.py` (Ubicado en `inventario_project/inventario/admin.py`)
```python
from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Configuración de la visualización en el panel administrativo para Producto.
    """
    # Columnas mostradas en el listado (incluye vista previa de la imagen cargada)
    list_display = ('id', 'mostrar_imagen', 'codigo', 'nombre', 'categoria', 'precio', 'fecha_creacion')
    list_filter = ('categoria', 'fecha_creacion')
    search_fields = ('codigo', 'nombre')
    ordering = ('-fecha_creacion',)

    fieldsets = (
        ('Información Básica', {
            'fields': ('codigo', 'nombre', 'categoria', 'imagen')
        }),
        ('Detalles Financieros', {
            'fields': ('precio',)
        }),
        ('Información Adicional', {
            'fields': ('descripcion',)
        }),
    )

    def mostrar_imagen(self, obj):
        if obj.imagen:
            return mark_safe(f'<img src="{obj.imagen.url}" style="width: 40px; height: 40px; object-fit: cover; border-radius: 6px; border: 1px solid rgba(0,0,0,0.1);" />')
        return mark_safe('<span style="color: #888; font-style: italic; font-size: 0.85rem;">Sin imagen</span>')
    
    mostrar_imagen.short_description = 'Imagen'
```

### 3. `settings.py` (Ubicado en `inventario_project/inventario_project/settings.py`)
```python
# Hito de configuración de aplicaciones y diseño Jazzmin en settings.py

INSTALLED_APPS = [
    'jazzmin',  # Se debe registrar antes de django.contrib.admin
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'inventario',  # Registro de nuestra aplicación local de inventario
]

LANGUAGE_CODE = 'es-es'  # Configura la interfaz en español
TIME_ZONE = 'America/Bogota'  # Ajuste de hora local
USE_I18N = True
USE_TZ = True

# Personalización del Panel Administrativo con Jazzmin
JAZZMIN_SETTINGS = {
    "site_title": "Inventario Tecnológico",
    "site_header": "TechInventory",
    "site_brand": "Tech Inventory Admin",
    "welcome_sign": "Bienvenido al Sistema de Inventario Tecnológico",
    "copyright": "Inventario Tecnológico Ltda.",
    "search_model": ["inventario.Producto"],
    "topmenu_links": [
        {"name": "Inicio", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"model": "inventario.Producto"},
    ],
    "show_sidebar": True,
    "navigation_expanded": True,
    "order_with_respect_to": ["inventario", "auth"],
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.group": "fas fa-users",
        "inventario": "fas fa-boxes",
        "inventario.producto": "fas fa-laptop",
    },
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",
    "related_modal_active": True,
    "changeform_format": "horizontal_tabs",
}

JAZZMIN_UI_TWEAKS = {
    "theme": "flatly",
    "dark_mode_theme": "darkly",
    "navbar": "navbar-dark navbar-navy",
    "sidebar": "sidebar-dark-navy",
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "success": "btn-success"
    }
}

# ==============================================================================
# CONFIGURACIÓN DE ARCHIVOS MULTIMEDIA (PARA IMÁGENES CARGADAS)
# ==============================================================================
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

### 4. Comandos CLI del Proyecto
Para inicializar y ejecutar el proyecto desde cero en la terminal:
```bash
# Crear entorno virtual e instalar dependencias (incluido Pillow para imágenes)
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Generar y aplicar migraciones en la base de datos
python manage.py makemigrations
python manage.py migrate

# Crear superusuario y correr pruebas
python manage.py createsuperuser
python manage.py test

# Iniciar servidor local
python manage.py runserver
```

---

## Fase 4. DevOps Básico (20 Puntos)

### Contenido de `README.md`
El proyecto incluye un archivo `README.md` con el nombre del proyecto, la especificación de las tecnologías utilizadas, y las instrucciones paso a paso para crear el entorno virtual, instalar dependencias, correr migraciones, realizar pruebas y arrancar el servidor.

### Comandos de Git para Primer Commit
```bash
git init
git add .
git commit -m "Initial commit: Tech Inventory Django Project with Jazzmin Admin and Image support"
```

### Flujo DevOps: Desarrollador -> Git -> GitHub -> Integración -> Despliegue
El flujo técnico automatizado sigue el siguiente camino:
1.  **Desarrollador (Local)**: Realiza cambios en los módulos, escribe pruebas en `tests.py` y verifica la sintaxis (PEP 8). Ejecuta de manera local `python manage.py test` para asegurar que el desarrollo es estable.
2.  **Git (Control de Versiones)**: El desarrollador registra los cambios de manera local mediante commits atómicos, permitiendo una trazabilidad exacta del historial del proyecto y guardando versiones seguras en diferentes ramas de desarrollo.
3.  **GitHub (Repositorio Remoto)**: El código se publica con `git push` a un servidor en la nube. GitHub actúa como la fuente de verdad del proyecto, posibilitando la colaboración y protegiendo ramas críticas de código.
4.  **Integración Continua (CI)**: Mediante un Webhook de GitHub, un servidor de automatización (como GitHub Actions o Jenkins) detecta el cambio, construye un entorno efímero idéntico al de producción, instala las dependencias de `requirements.txt` y ejecuta de forma automática `python manage.py test`. Si alguna prueba falla, el desarrollador es notificado inmediatamente y se previene la fusión de código roto.
5.  **Despliegue Continuo (CD)**: Si todas las pruebas automatizadas de integración son exitosas, el servidor empaqueta la aplicación (por ejemplo en un contenedor Docker) y realiza la entrega automática al servidor de producción final (AWS, Render, Heroku) sin intervención manual.

---

## Fase 5. Conclusiones (15 Puntos)

### 1. ¿Qué ventajas ofrece Django para el desarrollo rápido?
Django destaca como un framework de desarrollo ágil gracias a su filosofía de "baterías incluidas" y su enfoque estricto en el principio **DRY (Don't Repeat Yourself)**. Al proporcionar herramientas nativas como un ORM (Object-Relational Mapper) robusto, se elimina la necesidad de escribir sentencias SQL a mano y gestionar manualmente las conexiones de base de datos, acelerando el mapeo de tablas relacionales. Otra ventaja clave es su panel de administración autogenerado; al simplemente registrar un modelo como `Producto`, Django construye automáticamente una interfaz de gestión CRUD dinámica, segura e interactiva, ahorrando semanas de trabajo de diseño y programación web frontend. Además, Django integra por defecto seguridad contra inyecciones SQL, ataques XSS, Clickjacking y vulnerabilidades CSRF, garantizando que el desarrollo rápido no sacrifique la seguridad y permitiendo a los ingenieros centrarse únicamente en construir la lógica del negocio.

### 2. ¿Qué beneficios aporta GitHub dentro del ecosistema DevOps?
GitHub actúa como el núcleo de colaboración y automatización del desarrollo ágil moderno bajo el enfoque DevOps. Al centralizar los repositorios remotos de Git, proporciona una trazabilidad total y auditable de todo el código de un proyecto mediante ramas de desarrollo y herramientas de Pull Requests, donde los ingenieros pueden revisar y documentar cambios de código antes de incorporarlos a ramas de producción. Además, su herramienta nativa **GitHub Actions** facilita la implementación directa de flujos de Integración Continua (CI), permitiendo ejecutar de forma totalmente automatizada la suite de pruebas unitarias ante cada confirmación de código o pull request, garantizando que ningún error funcional llegue a producción. Esto reduce en gran medida las tareas operativas repetitivas, fomenta el feedback temprano entre el equipo de desarrollo y acelera de forma sustancial y segura el tiempo de despliegue en entornos reales.
