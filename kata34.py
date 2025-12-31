# Kata 34: Crea la clase Arbol
# ◦ Define un árbol genérico con un tronco y ramas como atributos.
# ◦ Métodos disponibles: crecer_tronco, nueva_rama, crecer_ramas, quitar_rama, info_arbol.
# ◦ Código a seguir:
#     1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de ramas.
#     2. Implementar el método crecer_tronco para aumentar la longitud del tronco en una unidad.
#     3. Implementar el método nueva_rama para agregar una nueva rama de longitud 1 a la lista de ramas.
#     4. Implementar el método crecer_ramas para aumentar en una unidad la longitud de todas las ramas existentes.
#     5. Implementar el método quitar_rama para eliminar una rama en una posición específica.
#     6. Implementar el método info_arbol para devolver información sobre la longitud del tronco, el número de ramas y sus longitudes.
# ◦ Caso de uso:
# a. Crear un árbol.
# b. Hacer crecer el tronco una unidad.
# c. Añadir una nueva rama.
# d. Hacer crecer todas las ramas una unidad.
# e. Añadir dos nuevas ramas.
# f. Retirar la rama situada en la posición 2.
# g. Obtener información sobre el árbol.

class Arbol:
    """
    Clase que representa un árbol genérico con funcionalidades de crecimiento y manejo de ramas.
    """
    def __init__(self):
        """Inicializa un árbol con tronco de longitud 1 y sin ramas."""
        self.tronco = 1
        self.ramas = []
    
    def crecer_tronco(self):
        """Aumenta la longitud del tronco en una unidad."""
        self.tronco += 1
    
    def nueva_rama(self):
        """Agrega una nueva rama de longitud 1 al árbol."""
        self.ramas.append(1)
    
    def crecer_ramas(self):
        """Aumenta en una unidad la longitud de todas las ramas existentes."""
        self.ramas = [longitud + 1 for longitud in self.ramas]
    
    def quitar_rama(self, posicion):
        """
        Elimina una rama en la posición especificada (índice base 0).
        
        Parámetros:
        posicion (int): Índice de la rama a eliminar
        
        Lanza:
        IndexError: Si la posición no es válida
        """
        if 0 <= posicion < len(self.ramas):
            del self.ramas[posicion]
        else:
            raise IndexError("Posición de rama no válida")
    
    def info_arbol(self):
        """
        Devuelve información detallada del árbol.
        
        Retorna:
        dict: Información con clave 'tronco' (longitud), 
              'ramas' (número de ramas) y 'longitudes' (lista de longitudes)
        """
        return {
            "tronco": self.tronco,
            "ramas": len(self.ramas),
            "longitudes": self.ramas.copy()
        }

# Caso de uso
arbol = Arbol()                 # a (Crear un árbol)
arbol.crecer_tronco()           # b
arbol.nueva_rama()              # c
arbol.crecer_ramas()            # d
arbol.nueva_rama()              # e (primera nueva rama)
arbol.nueva_rama()              # e (segunda nueva rama)
arbol.quitar_rama(1)            # f (elimina la segunda rama, como empieza en 0 el índice es 1)
info = arbol.info_arbol()       # g
print(info)  # {'tronco': 2, 'ramas': 2, 'longitudes': [2, 1]}