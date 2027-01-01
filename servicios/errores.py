class ErroresTienda(Exception):
        """Base de todos los errores de la tienda."""
        # Los mensajes que deben aparecer se pondran así

class PrecioInvalido(ErroresTienda):
        """Se coloca un precio que el programa no acepta (negativos, cero, letras)."""
        # Precio Ingresado no Válido, Escríbelo con números y separalos con un punto (Ejemplo: 12.50)

class NombreApodoVacio(ErroresTienda):
        """Se coloca "" en un nombre u apodo."""
        # El nombre no puede estar vacío

class ProductoNoExiste(ErroresTienda):
        """Se llama a un producto que no existe."""
        # El producto solicitado NO EXISTE

class ProductoRepetido(ErroresTienda):
        """Se trata de insertar un producto repetido."""
        # El producto 'var' ya existe. Búscalo con el nombre o apodo correspondiente

class ApodoRepetido(ErroresTienda):
        """Se trata de insertar un apodo repetido."""
        # El apodo 'var' ya existe. Búscalo con el nombre o apodo correspondiente