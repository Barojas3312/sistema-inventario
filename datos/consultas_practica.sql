-- Ordenados por nombre
SELECT nombre, precio_centavos, tipo_venta FROM productos ORDER BY nombre;

-- Solo los que tienen "coca" (dentro del %% puede ser COCA o Coca)
-- Al usar '%cocá%' no encuentra ninguna fila con el nombre
SELECT nombre, precio_centavos, tipo_venta FROM productos WHERE nombre LIKE '%coca%';

-- Solo los de granel
SELECT nombre, precio_centavos FROM productos WHERE tipo_venta = 'kilo';

-- Solo entre $10 y $30 (en pesos)
SELECT nombre, precio_centavos, tipo_venta FROM productos WHERE precio_centavos BETWEEN 1000 AND 3000;

-- Precio de 750g de queso chihuahua
-- Si se intenta poner en la operación precio_centavos * (750 / 1000) sale cero ya que SQL hace division entera primero en los parentesis
SELECT nombre, precio_centavos * 750 / 1000 AS precio_750g FROM productos WHERE nombre = 'queso chihuahua';

-- Cada producto con sus apodos
SELECT productos.nombre, apodos.apodo FROM productos JOIN apodos ON productos.id = apodos.id_pertenece;

-- Busca un producto a partir de su apodo para que salga solo una vez
SELECT DISTINCT productos.nombre, productos.precio_centavos FROM productos JOIN apodos ON productos.id = apodos.id_pertenece WHERE productos.nombre LIKE '%queso%' OR apodos.apodo LIKE '%queso%';

-- Producto sin apodos
SELECT productos.nombre FROM productos LEFT JOIN apodos ON productos.id = apodos.id_pertenece WHERE apodos.apodo IS NULL;