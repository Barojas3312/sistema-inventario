import sqlite3 as sql


def conectar(ruta):
    """Abre la base de datos"""
    con = sql.connect(ruta)
    con.execute("PRAGMA foreign_keys = ON")
    con.row_factory = sql.Row
    
    return con

from pathlib import Path

def crear_base(conexion):
    """Se obtienen las instrucciones y se ejecuta el SQL"""
    ruta = Path(__file__).parent/"esquema.sql"
    contenido = ruta.read_text(encoding="utf-8")
    conexion.executescript(contenido)

