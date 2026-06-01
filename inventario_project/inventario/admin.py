from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """
    Configuración del panel de administración para el modelo Producto.
    """
    # Columnas que se mostrarán en la lista (incluyendo vista previa)
    list_display = ('id', 'mostrar_imagen', 'codigo', 'nombre', 'categoria', 'precio', 'fecha_creacion')
    
    # Filtros laterales en el panel
    list_filter = ('categoria', 'fecha_creacion')
    
    # Campos que permiten búsquedas
    search_fields = ('codigo', 'nombre')
    
    # Criterio de ordenación por defecto
    ordering = ('-fecha_creacion',)

    # Organización de los campos en el formulario de edición/creación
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

