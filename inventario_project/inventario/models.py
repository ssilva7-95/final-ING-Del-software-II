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
