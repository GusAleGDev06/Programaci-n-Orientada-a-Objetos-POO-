"""
Caja Registradora - Pruebas Unitarias
Pruebas unitarias para validar el funcionamiento completo del sistema de caja registradora.
"""

import unittest
from models import Descuento, Producto, ItemCompra, Catalogo, Compra

# Tests: Descuento

class TestDescuento(unittest.TestCase):

    def test_descuento_porcentaje_valido(self):
        d = Descuento(20)
        self.assertEqual(d.porcentaje, 20)

    def test_descuento_calcula_monto_correctamente(self):
        d = Descuento(10)
        self.assertAlmostEqual(d.calcular(100), 10.0)

    def test_descuento_cero_no_descuenta_nada(self):
        d = Descuento(0)
        self.assertAlmostEqual(d.calcular(500), 0.0)

    def test_descuento_100_descuenta_todo(self):
        d = Descuento(100)
        self.assertAlmostEqual(d.calcular(200), 200.0)

    def test_descuento_porcentaje_negativo_lanza_error(self):
        with self.assertRaises(ValueError):
            Descuento(-5)

    def test_descuento_porcentaje_mayor_100_lanza_error(self):
        with self.assertRaises(ValueError):
            Descuento(101)

# Tests: Producto

class TestProducto(unittest.TestCase):

    def setUp(self):
        self.descuento = Descuento(25)
        self.producto_con_descuento = Producto("P001", "Leche", 100.0, self.descuento)
        self.producto_sin_descuento = Producto("P002", "Pan", 50.0)

    def test_producto_tiene_atributos_correctos(self):
        self.assertEqual(self.producto_sin_descuento.codigo, "P002")
        self.assertEqual(self.producto_sin_descuento.nombre, "Pan")
        self.assertEqual(self.producto_sin_descuento.precio, 50.0)

    def test_producto_precio_negativo_lanza_error(self):
        with self.assertRaises(ValueError):
            Producto("X", "Malo", -10.0)

    def test_producto_sin_descuento_precio_igual(self):
        self.assertAlmostEqual(self.producto_sin_descuento.precio_con_descuento, 50.0)

    def test_producto_con_descuento_aplica_correctamente(self):
        # 100 - 25% = 75
        self.assertAlmostEqual(self.producto_con_descuento.precio_con_descuento, 75.0)

    def test_tiene_descuento_retorna_true(self):
        self.assertTrue(self.producto_con_descuento.tiene_descuento())

    def test_tiene_descuento_retorna_false(self):
        self.assertFalse(self.producto_sin_descuento.tiene_descuento())

# Tests: ItemCompra

class TestItemCompra(unittest.TestCase):

    def setUp(self):
        self.producto = Producto("P003", "Arroz", 80.0, Descuento(50))

    def test_item_subtotal_sin_descuento(self):
        item = ItemCompra(self.producto, 3)
        self.assertAlmostEqual(item.subtotal_sin_descuento, 240.0)

    def test_item_subtotal_con_descuento(self):
        # 80 - 50% = 40 por unidad; x3 = 120
        item = ItemCompra(self.producto, 3)
        self.assertAlmostEqual(item.subtotal, 120.0)

    def test_item_ahorro_calculado(self):
        item = ItemCompra(self.producto, 3)
        self.assertAlmostEqual(item.ahorro, 120.0)

    def test_cantidad_default_es_uno(self):
        item = ItemCompra(self.producto)
        self.assertEqual(item.cantidad, 1)

    def test_cantidad_cero_lanza_error(self):
        with self.assertRaises(ValueError):
            ItemCompra(self.producto, 0)

    def test_cantidad_negativa_lanza_error(self):
        with self.assertRaises(ValueError):
            ItemCompra(self.producto, -2)

# Tests: Catalogo

class TestCatalogo(unittest.TestCase):

    def setUp(self):
        self.catalogo = Catalogo()
        self.p1 = Producto("A001", "Azúcar", 60.0)
        self.p2 = Producto("A002", "Sal", 30.0)
        self.catalogo.agregar_producto(self.p1)
        self.catalogo.agregar_producto(self.p2)

    def test_buscar_producto_existente(self):
        p = self.catalogo.buscar("A001")
        self.assertEqual(p.nombre, "Azúcar")

    def test_buscar_producto_inexistente_lanza_error(self):
        with self.assertRaises(ValueError):
            self.catalogo.buscar("ZZZ")

    def test_existe_retorna_true(self):
        self.assertTrue(self.catalogo.existe("A002"))

    def test_existe_retorna_false(self):
        self.assertFalse(self.catalogo.existe("X999"))

    def test_len_catalogo(self):
        self.assertEqual(len(self.catalogo), 2)

# Tests: Compra - escaneo y subtotal

class TestCompraEscaneo(unittest.TestCase):

    def setUp(self):
        self.catalogo = Catalogo()
        self.catalogo.agregar_producto(Producto("C001", "Fideos", 90.0))
        self.catalogo.agregar_producto(Producto("C002", "Aceite", 200.0, Descuento(10)))
        self.compra = Compra(self.catalogo)

    def test_escanear_producto_existente(self):
        self.compra.escanear("C001")
        self.assertEqual(len(self.compra.items), 1)

    def test_escanear_producto_inexistente_lanza_error(self):
        with self.assertRaises(ValueError):
            self.compra.escanear("XXXX")

    def test_escanear_mismo_producto_acumula_cantidad(self):
        self.compra.escanear("C001")
        self.compra.escanear("C001")
        self.assertEqual(len(self.compra.items), 1)
        self.assertEqual(self.compra.items[0].cantidad, 2)

    def test_subtotal_sin_descuentos(self):
        self.compra.escanear("C001", 2)  # 90 x2 = 180
        self.compra.escanear("C002", 1)  # 200 x1 = 200
        self.assertAlmostEqual(self.compra.subtotal(), 380.0)

    def test_total_con_descuentos(self):
        self.compra.escanear("C001", 2)  # 90 x2 = 180 (sin descuento)
        self.compra.escanear("C002", 1)  # 200 - 10% = 180
        self.assertAlmostEqual(self.compra.total(), 360.0)

    def test_ahorro_total(self):
        self.compra.escanear("C002", 1)  # ahorro: 20
        self.assertAlmostEqual(self.compra.ahorro_total(), 20.0)

    def test_cantidad_productos(self):
        self.compra.escanear("C001", 3)
        self.compra.escanear("C002", 2)
        self.assertEqual(self.compra.cantidad_productos(), 5)

# Tests: Compra - finalización

class TestCompraFinalizacion(unittest.TestCase):

    def setUp(self):
        self.catalogo = Catalogo()
        self.catalogo.agregar_producto(Producto("D001", "Yogur", 150.0, Descuento(20)))
        self.compra = Compra(self.catalogo)
        self.compra.escanear("D001", 2)  # 150 - 20% = 120 x2 = 240

    def test_finalizar_compra(self):
        self.compra.finalizar()
        self.assertTrue(self.compra.finalizada)

    def test_finalizar_compra_vacia_lanza_error(self):
        compra_vacia = Compra(self.catalogo)
        with self.assertRaises(RuntimeError):
            compra_vacia.finalizar()

    def test_finalizar_dos_veces_lanza_error(self):
        self.compra.finalizar()
        with self.assertRaises(RuntimeError):
            self.compra.finalizar()

    def test_escanear_en_compra_finalizada_lanza_error(self):
        self.compra.finalizar()
        with self.assertRaises(RuntimeError):
            self.compra.escanear("D001")

# Tests: Compra - cambio

class TestCompraCambio(unittest.TestCase):

    def setUp(self):
        self.catalogo = Catalogo()
        self.catalogo.agregar_producto(Producto("E001", "Café", 250.0, Descuento(20)))
        self.compra = Compra(self.catalogo)
        self.compra.escanear("E001", 1)  # 250 - 20% = 200
        self.compra.finalizar()

    def test_cambio_exacto(self):
        self.assertAlmostEqual(self.compra.calcular_cambio(200.0), 0.0)

    def test_cambio_con_vuelto(self):
        self.assertAlmostEqual(self.compra.calcular_cambio(500.0), 300.0)

    def test_pago_insuficiente_lanza_error(self):
        with self.assertRaises(ValueError):
            self.compra.calcular_cambio(100.0)

    def test_cambio_sin_finalizar_lanza_error(self):
        catalogo = Catalogo()
        catalogo.agregar_producto(Producto("E002", "Té", 80.0))
        compra = Compra(catalogo)
        compra.escanear("E002")
        with self.assertRaises(RuntimeError):
            compra.calcular_cambio(100.0)

# Tests: Flujo completo de caja

class TestFlujoCompleto(unittest.TestCase):
    """Simula un flujo real de atención al cliente en la caja."""

    def setUp(self):
        self.catalogo = Catalogo()
        self.catalogo.agregar_producto(Producto("F001", "Detergente", 300.0, Descuento(15)))
        self.catalogo.agregar_producto(Producto("F002", "Esponja", 50.0))
        self.catalogo.agregar_producto(Producto("F003", "Jabón", 80.0, Descuento(50)))

    def test_flujo_completo_cajero(self):
        compra = Compra(self.catalogo)

        # Cajero escanea productos
        compra.escanear("F001", 1)   # 300 - 15% = 255
        compra.escanear("F002", 3)   # 50 x3 = 150
        compra.escanear("F003", 2)   # 80 - 50% = 40 x2 = 80

        # Verificar subtotal antes de descuentos
        # F001: 300, F002: 150, F003: 160 → total sin desc: 610
        self.assertAlmostEqual(compra.subtotal(), 610.0)

        # Verificar total con descuentos: 255 + 150 + 80 = 485
        self.assertAlmostEqual(compra.total(), 485.0)

        # Verificar ahorro total: 610 - 485 = 125
        self.assertAlmostEqual(compra.ahorro_total(), 125.0)

        # Finalizar compra
        compra.finalizar()
        self.assertTrue(compra.finalizada)

        # Cliente paga con $500
        cambio = compra.calcular_cambio(500.0)
        self.assertAlmostEqual(cambio, 15.0)

    def test_escanear_mismo_producto_multiples_veces(self):
        compra = Compra(self.catalogo)
        compra.escanear("F002")
        compra.escanear("F002")
        compra.escanear("F002")
        # Debe haber 1 solo item con cantidad 3
        self.assertEqual(len(compra.items), 1)
        self.assertEqual(compra.items[0].cantidad, 3)
        self.assertAlmostEqual(compra.total(), 150.0)

    def test_compra_solo_productos_sin_descuento(self):
        compra = Compra(self.catalogo)
        compra.escanear("F002", 4)  # 50 x4 = 200
        compra.finalizar()
        self.assertAlmostEqual(compra.subtotal(), 200.0)
        self.assertAlmostEqual(compra.total(), 200.0)
        self.assertAlmostEqual(compra.ahorro_total(), 0.0)
        self.assertAlmostEqual(compra.calcular_cambio(200.0), 0.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)