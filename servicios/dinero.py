def a_texto(centavos):
    """Convierte centavos a texto."""
    return f"${(centavos / 100):.2f}"


def a_centavos(texto):
    """Convierte texto a centavos."""
    precio = round(float(texto.replace("$", "")) * 100)
    if precio <= 0:
        raise ValueError("El precio no puede ser negativo")
    else:
        return precio

def precio_granel(precio_kilo_centavos, gramos):
    """Saca el precio a granel de un producto."""
    if precio_kilo_centavos <= 0 or gramos <= 0:
        raise ValueError("No puede haber precios negativos o iguales a cero")
    else:
        return (precio_kilo_centavos * gramos) / 1000

def redondear_a_peso(centavos):
    """Redondea hacia el siguiente peso a partir de los 50 centavos"""
    return (centavos + 50) // 100 * 100

