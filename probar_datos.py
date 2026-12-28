from datos.conexion import conectar, crear_base
from datos.repositorio import ProductoRepositorio


con = conectar(":memory:")
crear_base(con)
repo = ProductoRepositorio(con)

print(repo.agregar("queso fresco", 14000, "kilo"))
print(repo.agregar_apodo(1, "queso"))
print(repo.obtener(1))

print(repo.obtener(99))

print(repo.agregar("cigarros marshall", 400, "pieza"))
print(repo.agregar_apodo(2, "cigarro economico"))
print(repo.agregar_apodo(2, "marshall"))
print(repo.obtener(2))


print(repo.agregar("coca 1.5L", 2500, "pieza"))
print(repo.obtener(3))
print("\n\n")

print(repo.listar())
print("\n\n")

print(repo.buscar("queso"))
print(repo.buscar("cigarro economico"))
print(repo.buscar("coca"))

print("\n\n")
print(repo.actualizar_precio(1, 15000))
print(repo.obtener(1))
print(repo.actualizar_precio(99, 15000))

print("\n\n Ahora la prueba de SQLi\n")
print(repo.agregar("x'); DROP TABLE apodos; --", 100, "pieza"))
print(repo.listar())
print(repo.buscar("queso"))

print("\n Esto debe marcar Error\n")
print(repo.agregar_apodo(99, "fantasma"))