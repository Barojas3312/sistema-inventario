class ProductoRepositorio:
    def __init__(self, conexion):
        self.conexion = conexion

    def agregar(self, nombre, precio_centavos, tipo):
        """Agregar un producto y devuelve su id"""
        cur = self.conexion.execute(
            "INSERT INTO productos (nombre, precio_centavos, tipo_venta) VALUES (?, ?, ?)",
            (nombre, precio_centavos, tipo),
        )
        return cur.lastrowid

    def obtener(self, producto_id):
        """Devuelve un producto mediante su id, si no existe devuelve None"""
        cur = self.conexion.execute(
            "SELECT id, nombre, precio_centavos, tipo_venta FROM productos WHERE id = ?",
            (producto_id,),
        )
        fila = cur.fetchone()
        if fila is None:
            return None
        else:
            return dict(fila)


    def listar(self):
            """Ordena los productos en orden alfabetico"""
            productos = []

            cur = self.conexion.execute(
                 "SELECT id, nombre, precio_centavos, tipo_venta, actualizado FROM productos ORDER BY nombre"
            )
    
            for fila in cur:
                productos.append(dict(fila))
    
            return productos





    def agregar_apodo(self, producto_id, apodo):
         """Agrega un apodo y devuelve su id de la tabla apodos"""
         cur = self.conexion.execute(
              "INSERT INTO apodos (id_pertenece, apodo) VALUES (?, ?)",
              (producto_id, apodo),
         )
         return cur.lastrowid

    def buscar(self, texto):
         """lista los productos que tengan el nombre u apodo solicitado"""
         patron = "%" + texto + "%"
         cur = self.conexion.execute(
              """SELECT DISTINCT productos.id, productos.nombre, productos.precio_centavos, productos.tipo_venta, productos.actualizado 
              FROM productos LEFT JOIN apodos 
              ON productos.id = apodos.id_pertenece 
              WHERE productos.nombre LIKE ? OR apodos.apodo LIKE ?""",
              (patron, patron),
         )
         productos = []

         for fila in cur:
            productos.append(dict(fila))

         return productos

    def actualizar_precio(self, producto_id, precio_centavos):
        """Cambia el precio y fecha de actualizacion de un producto"""
        cur = self.conexion.execute(
            "UPDATE productos SET precio_centavos = ?, actualizado = CURRENT_TIMESTAMP WHERE id = ?",
            (precio_centavos, producto_id),
        )
        return cur.rowcount
