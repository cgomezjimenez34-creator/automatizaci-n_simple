import re
from utils.sanitizar import sanitizar

def extraer_ciudad(texto):
    texto = sanitizar(texto).strip(" ¿?¡!.,")
    m = re.search(r"\b(?:clima|temperatura|tiempo)\b\s*(?:actual\b\s*)?(?:(?:en|de)\b\s*)?(.*)", texto)
    return re.sub(r"\s+por favor$", "", m.group(1) if m else texto).strip(" ¿?¡!.,")

def extraer_empresa(texto):
    texto = sanitizar(texto).strip(" ¿?¡!.,")
    m = re.search(r"\b(?:precio|valor|cotizacion|accion(?:es)?|stock)\b\s*(.*)", texto)
    empresa = m.group(1) if m else texto
    empresa = re.sub(r"^(?:(?:actual|de|del|la|el|una|un|accion(?:es)?)\b\s*)+", "", empresa)
    return re.sub(r"\s+por favor$", "", empresa).strip(" ¿?¡!.,")
