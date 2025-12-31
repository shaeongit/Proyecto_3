# Kata 13: Genera una función que, para un conjunto de caracteres, devuelva una lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no pueden estar repetidas. Usa la función map().
def convertir_may_min(caracteres):
    """
    Convierte un conjunto de caracteres a una lista de tuplas con
    versión mayúscula y minúscula de cada letra única.
    
    Parámetros:
    caracteres (str): Cadena de caracteres
    
    Retorna:
    list: Lista de tuplas (mayúscula, minúscula) para cada letra única, ordenadas alfabéticamente
    
    Problemas corregidos:
    1. Ahora trata mayúsculas y minúsculas como la misma letra al eliminar duplicados
    2. Ordena alfabéticamente el resultado para tener consistencia
    """
    # Filtramos solo letras y las normalizamos a minúsculas para eliminar duplicados
    letras_unicas = {c.lower() for c in caracteres if c.isalpha()}
    
    # Ordenamos alfabéticamente para tener un resultado consistente
    letras_ordenadas = sorted(letras_unicas)
    
    # Usamos map para crear las tuplas con versión mayúscula y minúscula
    resultado = map(lambda letra: (letra.upper(), letra.lower()), letras_ordenadas)
    return list(resultado)

# Ejemplo:
print(convertir_may_min("aAbBcC123"))  # [('A', 'a'), ('B', 'b'), ('C', 'c')]
print(convertir_may_min("Python3!"))   # [('H', 'h'), ('N', 'n'), ('O', 'o'), ('P', 'p'), ('T', 't'), ('Y', 'y')]