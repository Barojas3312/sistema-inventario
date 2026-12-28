from pathlib import Path
from datos.conexion import conectar
from datos.repositorio import ProductoRepositorio

ruta = Path(__file__).parent/"datos"/"tienda.db"
con = conectar(ruta)
repo = ProductoRepositorio(con)

# Busca los productos que tengan "queso" en el nombre o apodo
for producto in repo.buscar("queso"):
    print(producto["nombre"], producto["precio_centavos"] / 100)

print("\n\n")

# Busca los productos que tengan "sabritas" en el nombre o apodo
for producto in repo.buscar("sabritas"):
    print(producto["nombre"], producto["precio_centavos"] / 100)

