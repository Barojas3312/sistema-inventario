import sqlite3
from servicios.dinero import a_centavos
from servicios.errores import NombreApodoVacio, ProductoRepetido, PrecioInvalido, ProductoNoExiste, ApodoRepetido

class TiendaServicio:
    def __init__(self, repositorio, conexion):
        self.repo = repositorio
        self.con = conexion

    def agregar(self, nombre, precio_texto, tipo_venta):
        """Prevención de errores con el metodo agregar, devuelve el id del producto"""
        nombre = nombre.strip()
        if not nombre:
            raise NombreApodoVacio("El nombre no puede estar vacío.")
        try: 
             precio = a_centavos(precio_texto)
        except ValueError as error:
            raise PrecioInvalido("Precio Ingresado no Válido, Escríbelo con números y separalos con un punto (Ejemplo: 12.50)") from error
        
        try:
            producto_id = self.repo.agregar(nombre, precio, tipo_venta)
        except sqlite3.IntegrityError as error:
            self.con.rollback()
            raise ProductoRepetido(f"El producto '{nombre}' ya existe. Búscalo con el nombre o apodo correspondiente.") from error

        self.con.commit()
        return producto_id

    def cambiar_precio(self, producto_id, precio_texto):
        """Prevencion de errores con el metodo actualizar precio, devuelve cuantas filas cambiaron"""
        try: 
            precio = a_centavos(precio_texto)
        except ValueError as error:
            raise PrecioInvalido("Precio Ingresado no Válido, Escríbelo con números y separalos con un punto (Ejemplo: 12.50)") from error
        
        filas_actualizadas = self.repo.actualizar_precio(producto_id, precio)
        if filas_actualizadas == 0:
            self.con.rollback()
            raise ProductoNoExiste("El producto solicitado NO EXISTE")
        else:
            self.con.commit()
            return filas_actualizadas


    def agregar_apodo(self, id_pertenece, apodo):
        """Prevencion de errores con el metodo de agregar apodo, devuelve el id del apodo"""
        apodo = apodo.strip()
        if not apodo:
            raise NombreApodoVacio("El apodo no puede estar vacío.")
        if self.repo.obtener(id_pertenece) is None:
            raise ProductoNoExiste("El producto solicitado NO EXISTE.") # foreign key
        try:
            id_apodo = self.repo.agregar_apodo(id_pertenece, apodo)
        except sqlite3.IntegrityError:
            self.con.rollback()
            raise ApodoRepetido(f"El apodo {apodo} ya existe. Búscalo con el nombre o apodo correspondiente.") # UNIQUE
        self.con.commit()
        return id_apodo
        




        