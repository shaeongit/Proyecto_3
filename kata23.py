# Kata 23: Concatena una lista de palabras. Usa la función reduce().
from functools import reduce

def concatenar_palabras(palabras):
    """
    Concatena una lista de palabras en un solo string.
    
    Parámetros:
    palabras (list): Lista de strings
    
    Retorna:
    str: Palabras concatenadas con espacios entre ellas
    """
    return reduce(lambda acc, palabra: f"{acc} {palabra}".strip(), palabras, "")

# Ejemplo:
print(concatenar_palabras(["Hola", "mundo", "desde", "Matrix"]))  # "Hola mundo desde Matrix"