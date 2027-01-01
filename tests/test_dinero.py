import unittest
from servicios.dinero import a_centavos, a_texto, precio_granel ,redondear_a_peso

class TestACentavos(unittest.TestCase):
    def test_transforma_a_centavos(self):
        self.assertEqual(a_centavos("12.50"), 1250)
        self.assertEqual(a_centavos(" 12.50 "), 1250)
        self.assertEqual(a_centavos("$12.50"), 1250)
        self.assertEqual(a_centavos("15"), 1500)
        self.assertEqual(a_centavos("3.5"), 350)

    def test_redondea_centavos(self):
        self.assertEqual(a_centavos("19.99"), 1999)

    

    def test_rechaza_texto(self):
        for texto in ["12,50", "1,250", "", "abc"]:
            with self.subTest(texto=texto):
                with self.assertRaises(ValueError):
                    a_centavos(texto)

    def test_rechaza_negativos(self):
        with self.assertRaises(ValueError):
            a_centavos("-5")
            a_centavos("0")



class TestATexto(unittest.TestCase):
    def test_a_texto(self):
        self.assertEqual(a_texto(1250), "$12.50")
        self.assertEqual(a_texto(1205), "$12.05")
    

class TestAPrecioGranel(unittest.TestCase):
    def test_a_granel(self):
        with self.assertRaises(ValueError):
            precio_granel(14000, 0)
            precio_granel(14000, -100)
            precio_granel(0, 140)

class TestARedondeo(unittest.TestCase):
    def test_a_redondeo_centavos(self):
        self.assertEqual(redondear_a_peso(4662), 4700)
        self.assertEqual(redondear_a_peso(4650), 4700)
        self.assertEqual(redondear_a_peso(4630), 4600)
        self.assertEqual(redondear_a_peso(4600), 4600) 

    