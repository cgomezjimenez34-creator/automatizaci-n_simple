import io
import unittest
from unittest.mock import patch
from main import chatbot, procesar_input
from utils.sanitizar import sanitizar
from utils.consultas import extraer_ciudad, extraer_empresa
from funciones_agente.obtener_clima import obtener_clima
from funciones_agente.obtener_precio_accion import resolver_ticker

class ChatbotTests(unittest.TestCase):
    def test_normalizacion(self):
        self.assertEqual(sanitizar("  ACCIÓN  Peñón Ü  "), "accion penon u")

    def test_ciudades(self):
        for pregunta, ciudad in [("clima en Ensenada", "ensenada"), ("¿Cuál es la temperatura actual en Ciudad de México?", "ciudad de mexico"), ("clima en Londres", "londres")]:
            with self.subTest(pregunta=pregunta):
                self.assertEqual(extraer_ciudad(pregunta), ciudad)

    def test_empresa_y_ticker(self):
        self.assertEqual(extraer_empresa("¿Cuál es el precio de una acción de Microsoft?"), "microsoft")
        self.assertEqual(resolver_ticker("PRECIO ACCIÓN TESLA"), "TSLA")
        self.assertEqual(resolver_ticker("acción WALMEX.MX"), "WALMEX.MX")
        self.assertIsNone(resolver_ticker("precio de empresa desconocida"))

    def test_enrutamiento(self):
        self.assertIs(procesar_input("TEMPERATURA en Oaxaca"), obtener_clima)
        self.assertIsNotNone(procesar_input("ACCIÓN Apple"))
        self.assertIsNone(procesar_input("hola"))
        self.assertIsNone(procesar_input("reaccion"))

    def test_clima_sin_ciudad(self):
        self.assertIn("Indica una ciudad", obtener_clima(None, "clima"))

    def test_salida(self):
        with patch("builtins.input", side_effect=["", "hola", "ADIÓS"]), patch("sys.stdout", new_callable=io.StringIO) as salida:
            chatbot()
            self.assertIn("No entendí", salida.getvalue())
            self.assertIn("Hasta luego", salida.getvalue())

if __name__ == "__main__":
    unittest.main(verbosity=2)
