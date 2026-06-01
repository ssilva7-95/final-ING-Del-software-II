from django.test import TestCase
from django.db import IntegrityError
from django.core.exceptions import ValidationError
from .models import Producto


class ProductoModelTest(TestCase):
    """
    Pruebas unitarias para el modelo Producto.
    """

    def setUp(self):
        # Crear un producto de prueba
        self.producto = Producto.objects.create(
            codigo="HW-001",
            nombre="Teclado Mecánico RGB",
            categoria="Hardware",
            precio=49.99,
            descripcion="Teclado mecánico con switches red y retroiluminación RGB."
        )

    def test_creacion_producto_exitoso(self):
        """Valida que un producto se cree correctamente con sus campos."""
        self.assertEqual(self.producto.codigo, "HW-001")
        self.assertEqual(self.producto.nombre, "Teclado Mecánico RGB")
        self.assertEqual(self.producto.categoria, "Hardware")
        self.assertEqual(self.producto.precio, 49.99)
        self.assertEqual(self.producto.descripcion, "Teclado mecánico con switches red y retroiluminación RGB.")
        self.assertIsNotNone(self.producto.fecha_creacion)

    def test_codigo_unico(self):
        """Valida que la base de datos impida códigos duplicados."""
        with self.assertRaises(IntegrityError):
            Producto.objects.create(
                codigo="HW-001",  # Mismo código que setUp
                nombre="Mouse Gamer",
                categoria="Hardware",
                precio=29.99
            )

    def test_representacion_cadena(self):
        """Valida el método __str__ del modelo."""
        self.assertEqual(str(self.producto), "HW-001 - Teclado Mecánico RGB")

    def test_categoria_opciones_invalidas(self):
        """Valida que no se admitan categorías fuera de las establecidas en choices si se ejecuta full_clean."""
        producto_invalido = Producto(
            codigo="SW-002",
            nombre="Licencia de Windows Pro",
            categoria="CategoriaInvalida",
            precio=120.00
        )
        with self.assertRaises(ValidationError):
            producto_invalido.full_clean()
