-- test de constraits para productos
INSERT INTO productos(nombre, precio_centavos, tipo_venta) VALUES
	('negativo', -12, 'kilo');

INSERT INTO productos(nombre, precio_centavos, tipo_venta) VALUES
	('litro', 1500, 'litro');

INSERT INTO productos(nombre, precio_centavos, tipo_venta) VALUES
	(NULL, 1500, 'kilo');

-- test de constraits para apodos
INSERT INTO apodos(id_pertenece, apodo) VALUES
	(99, 'xdd');

INSERT INTO apodos(id_pertenece, apodo) VALUES
	(2, 'coca');