# SISTEMA INVENTARIO
_Con el objetivo de dejar de memorizar precios y datos sobre productos en específico se realiza este software sencillo en Python con uso de FastAPI, SQLite y una página web para celular y PC._

## Estado
__En desarrollo, Etapa 1__.

## Requisitos de Uso
__Python 3.14.6__

_FastAPI se instala con el comando_ `pip install FastAPI`

_SQLite viene incluido en la biblioteca estándar de Python_

## Como Correrlo
1. Crear el entorno virtual:
```powershell
py -3.14 -m venv .venv
```
2. Activarlo (PowerShell):
```powershell
.\.venv\Scripts\Activate.ps1
```
3. Ejecutar:
```powershell
python main.py
```

## Estructura
- `main.py`: arranque del programa
- `datos/`: lo único que se comunica con la base de datos
- `servicios/`: las reglas y opciones de la tienda
- `api/`: la comunicación entre la pagina web y el servidor
- `interfaz/`: frontend de la pagina web
- `tests/`: pruebas automaticas para comprobar que las reglas funcionen
- `respaldos/`: copia de seguridad de la base de datos