# Kata 22: Dada una lista numérica, obtén el producto total de los valores. Usa la función reduce().
from functools import reduce

def producto_total(numeros):
    """
    Calcula el producto de todos los números en una lista.
    
    Parámetros:
    numeros (list): Lista de números
    
    Retorna:
    int/float: Producto de todos los elementos
    
    Nota: Si la lista está vacía, devuelve 1 (elemento neutro de la multiplicación)
    """
    return reduce(lambda x, y: x * y, numeros, 1)

# Ejemplo:
print(producto_total([2, 3, 4]))  # 24
print(producto_total([]))         # 1