from django.shortcuts import render
from .models import Producto


def index(request):
    """
    Vista pública para el Usuario Final que permite buscar y filtrar productos,
    mostrando estadísticas en tiempo real y una interfaz moderna.
    """
    query = request.GET.get('q', '')
    categoria = request.GET.get('categoria', '')

    productos = Producto.objects.all()

    # Aplicar búsqueda por código o nombre (case-insensitive)
    if query:
        productos = productos.filter(codigo__icontains=query) | productos.filter(nombre__icontains=query)

    # Aplicar filtrado por categoría
    if categoria and categoria != 'Todas':
        productos = productos.filter(categoria=categoria)

    # Estadísticas para el Dashboard de la Landing Page
    total_count = Producto.objects.count()
    hardware_count = Producto.objects.filter(categoria='Hardware').count()
    software_count = Producto.objects.filter(categoria='Software').count()
    redes_count = Producto.objects.filter(categoria='Redes').count()
    otros_count = Producto.objects.filter(categoria='Otros').count()

    # Obtener categorías únicas definidas en el modelo
    categorias = [choice[0] for choice in Producto.CATEGORIA_CHOICES]

    context = {
        'productos': productos,
        'categorias': categorias,
        'query': query,
        'selected_categoria': categoria,
        'total_count': total_count,
        'hardware_count': hardware_count,
        'software_count': software_count,
        'redes_count': redes_count,
        'otros_count': otros_count,
    }
    return render(request, 'inventario/index.html', context)
