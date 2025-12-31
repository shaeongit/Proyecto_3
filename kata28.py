# Kata 28: Crea una función que busque y devuelva el primer elemento duplicado en una lista dada.
def primer_duplicado(lista):
    """
    Encuentra el primer elemento duplicado en una lista.
    
    Parámetros:
    lista (list): Lista de elementos
    
    Retorna:
    El primer elemento duplicado encontrado, o None si no hay duplicados
    """
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None

# Ejemplo:
print(primer_duplicado([1, 2, 3, 2, 4]))  # 2
print(primer_duplicado(["a", "b", "a", "c"]))  # "a"
print(primer_duplicado([1, 2, 3, 4]))  # None