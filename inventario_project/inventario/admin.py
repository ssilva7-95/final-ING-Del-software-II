from django.contrib import admin
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Producto.
    """
    # Columnas que se mostrarán en la lista
    list_display = ('id', 'codigo', 'nombre', 'categoria', 'precio', 'fecha_creacion')
    
    # Filtros laterales en el panel
    list_filter = ('categoria', 'fecha_creacion')
    
    # Campos que permiten búsquedas
    search_fields = ('codigo', 'nombre')
    
    # Criterio de ordenación por defecto
    ordering = ('-fecha_creacion',)

    # Organización de los campos en el formulario de edición/creación
    fieldsets = (
        ('Información Básica', {
            'fields': ('codigo', 'nombre', 'categoria')
        }),
        ('Detalles Financieros', {
            'fields': ('precio',)
        }),
        ('Información Adicional', {
            'fields': ('descripcion',)
        }),
    )
