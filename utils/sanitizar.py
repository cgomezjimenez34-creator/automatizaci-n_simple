import unicodedata

def sanitizar(texto):
    texto = unicodedata.normalize("NFD", texto.lower())
    return " ".join("".join(c for c in texto if not unicodedata.combining(c)).split())
