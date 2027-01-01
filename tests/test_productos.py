import unittest
from servicios.errores import NombreApodoVacio, PrecioInvalido, ProductoRepetido, ApodoRepetido, ProductoNoExiste
from datos.conexion import conectar, crear_base
from datos.repositorio import ProductoRepositorio
from servicios.productos import TiendaServicio

class TestProductosServicio(unittest.TestCase):
    def setUp(self):
        self.con = conectar(":memory:")
        crear_base(self.con)
        self.repo = ProductoRepositorio(self.con)
        self.servicio = TiendaServicio(self.repo, self.con)

    def tearDown(self):
        self.con.close()

    def test_agrega(self):
        producto_id = self.servicio.agregar("tortillas de maiz medio kilo", "$15.00", "pieza")
        self.assertEqual(self.repo.obtener(producto_id)["nombre"], "tortillas de maiz medio kilo")

    def test_guarda_en_centavos(self):
        producto_id = self.servicio.agregar("Coca 600 ml", "$12.50", "pieza")
        self.assertEqual(self.repo.obtener(producto_id)["precio_centavos"], 1250)

    def test_rechaza_nombre_vacio(self):
        with self.assertRaises(NombreApodoVacio):
            self.servicio.agregar(" ", "$12.50", "pieza")


    def test_rechaza_precio_invalido(self):
        with self.assertRaises(PrecioInvalido):
            self.servicio.agregar("Coca 600 ml", "abc", "pieza") # precio no puede ser "abc"


    def test_rechaza_producto_repetido(self):
        self.servicio.agregar("Coca 600 ml", "$12.50", "pieza") 
        with self.assertRaises(ProductoRepetido):
            self.servicio.agregar("Coca 600 ml", "$12.50", "pieza") # producto repetido

    def test_cambiar_precio(self):
        with self.assertRaises(PrecioInvalido):
            self.servicio.cambiar_precio(1, "-2") # precio no puede ser negativo
        with self.assertRaises(ProductoNoExiste):
            self.servicio.cambiar_precio(99, "15") # id que no existe. El id 99 no existe en este caso

    def test_agregar_apodo(self):
        producto_id = self.servicio.agregar("Lapiz", "6", "pieza")

        with self.assertRaises(NombreApodoVacio):
            self.servicio.agregar_apodo(producto_id, "  ") # apodo vacio
        with self.assertRaises(ProductoNoExiste):
            self.servicio.agregar_apodo(99, "apodo1") # id que no existe. El id 99 no existe en este caso

        self.servicio.agregar_apodo(producto_id, "apodo1")
        with self.assertRaises(ApodoRepetido):
            self.servicio.agregar_apodo(producto_id, "apodo1") #apodo repetido

    def test_cambia_el_precio(self):
        producto_id = self.servicio.agregar("Lapiz", "6", "pieza")
        self.servicio.cambiar_precio(producto_id, "15")
        self.assertEqual(self.repo.obtener(producto_id)["precio_centavos"], 1500)


    def test_guarda_el_apodo(self):
        producto_id = self.servicio.agregar("Lapiz", "6", "pieza")
        self.servicio.agregar_apodo(producto_id, "grafito")
        self.assertEqual(len(self.repo.buscar("grafito")), 1)