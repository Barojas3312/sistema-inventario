import unittest
from servicios.texto import normalizar

class TestATexto(unittest.TestCase):
    def test_mayusculas(self):
        self.assertEqual(normalizar("AZUCAR"), "azucar")
        self.assertEqual(normalizar("Coca 600 ml"), "coca 600 ml")
        self.assertEqual(normalizar("Piña"), "pina") #unicode cambia "ñ" por "n" pero en la bd no cambia nada

    def test_espacios(self):
        self.assertEqual(normalizar(" coca "), "coca")

    def test_acentos(self):
        self.assertEqual(normalizar("AZÚCAR"), "azucar")