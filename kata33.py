# Kata 33: Crea una función lambda que sume elementos correspondientes de dos listas dadas.
def sumar_listas(lista1, lista2):
    """
    Suma elementos correspondientes de dos listas dadas.
    
    Parámetros:
    lista1 (list): Primera lista de números
    lista2 (list): Segunda lista de números
    
    Retorna:
    list: Nueva lista con la suma de elementos en las mismas posiciones
    
    Nota: Si las listas tienen diferente longitud, se trunca al tamaño de la lista más corta.
    Ejemplo:
    >>> sumar_listas([1, 2, 3], [4, 5, 6])
    [5, 7, 9]
    """
    return list(map(lambda x, y: x + y, lista1, lista2))

# Ejemplo:
lista_a = [1, 2, 3]
lista_b = [4, 5, 6]
resultado = sumar_listas(lista_a, lista_b)
print(resultado)  # [5, 7, 9]