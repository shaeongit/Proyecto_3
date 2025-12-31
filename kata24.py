# Kata 24: Calcula la diferencia total en los valores de una lista. Usa la función reduce().
from functools import reduce

def diferencia_total(numeros):
    """
    Calcula la diferencia acumulada entre elementos consecutivos.
    Ejemplo: [10, 3, 2] -> (10 - 3) = 7, luego (7 - 2) = 5
    
    Parámetros:
    numeros (list): Lista de números
    
    Retorna:
    int/float: Diferencia total acumulada
    
    Lanza:
    ValueError: Si la lista tiene menos de 2 elementos
    """
    if len(numeros) < 2:
        raise ValueError("Se necesitan al menos 2 números para calcular diferencias")
    
    return reduce(lambda x, y: x - y, numeros)

# Ejemplo:
print(diferencia_total([10, 3, 2]))  # 5
print(diferencia_total([20, 5, 3, 1]))  # 11