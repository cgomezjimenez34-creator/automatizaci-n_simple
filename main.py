"""Chatbot de consola basado en reglas."""
import re
from funciones_agente.obtener_clima import obtener_clima
from funciones_agente.obtener_precio_accion import obtener_precio_accion
from utils.sanitizar import sanitizar

def procesar_input(texto):
    texto = sanitizar(texto)
    if re.search(r"\b(clima|temperatura|tiempo)\b", texto):
        return obtener_clima
    if re.search(r"\b(precio|valor|cotizacion|accion(?:es)?|stock)\b", texto):
        return obtener_precio_accion
    return None

def chatbot(driver=None):
    print("*** Chatbot de clima y acciones v1.1 ***")
    print("Ejemplos: clima en Guadalajara | precio de Microsoft | acción TSLA")
    print("Las acciones muestran el último cierre disponible y su moneda.")
    print("Escribe salir para terminar.\n")
    while True:
        try:
            consulta = input("--> ").strip()
            if not consulta:
                continue
            if sanitizar(consulta).strip("¿?¡!.,") in {"salir", "exit", "quit", "adios"}:
                break
            funcion = procesar_input(consulta)
            print(">>>", funcion(driver, consulta) if funcion else "No entendí la solicitud. Pregunta por clima o precio de una acción.")
        except (KeyboardInterrupt, EOFError):
            break
    print("\n>>> ¡Hasta luego!")

if __name__ == "__main__":
    chatbot()
