import unicodedata

def normalizar(texto):
    """Devuelve el texto en minúsculas, sin acentos ni espacios."""
    separado = unicodedata.normalize("NFD", texto)
    resultado = ""
    for letra in separado.strip().lower():
        if unicodedata.combining(letra) == 0:
            resultado += letra
    return resultado