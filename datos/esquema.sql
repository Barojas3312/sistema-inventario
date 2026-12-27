PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS productos (
id INTEGER PRIMARY KEY,
nombre TEXT NOT NULL,

-- Precio en centavos. Para guardarlo se pone el precio en pesos por 100
-- Y para mostrarlo se divide entre 100. Ejemplo: $18.50 se guarda como 1850.
precio_centavos INTEGER NOT NULL CHECK (precio_centavos > 0),

-- Establece si se vende pesando por kilo, o por pieza. 
-- Ejemplo una bolsa de 1kg de azucar es pieza, mientras que kilo seria vender por separado, el azucar puede ser 300 gramos pero se toma en cuenta cuanto cuesta el kilo.
tipo_venta TEXT NOT NULL CHECK (tipo_venta IN ('kilo', 'pieza')), 

-- Fecha y hora del último cambio de precio. SQLite la llena sola al insertar por primera vez.
-- Sin embargo, se tiene que actualizar con UPDATE cada que se cambie el precio
actualizado TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,

UNIQUE (nombre)
);

CREATE TABLE IF NOT EXISTS apodos (
id INTEGER PRIMARY KEY,

-- Id del producto al que pertenece este apodo.
-- Si se borra ese producto, se borra los apodos que lo relacionan.
id_pertenece INTEGER NOT NULL REFERENCES productos(id) ON DELETE CASCADE,

apodo TEXT NOT NULL,
UNIQUE (id_pertenece, apodo)
);