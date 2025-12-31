# Kata 27: Crea una función que calcule el promedio de una lista de números.
def calcular_promedio_simple(numeros):
    """
    Calcula el promedio de una lista de números.
    
    Parámetros:
    numeros (list): Lista de números (int/float)
    
    Retorna:
    float: Promedio de los números
    
    Lanza:
    ValueError: Si la lista está vacía
    TypeError: Si algún elemento de la lista no es un número
    """
    if not numeros:
        raise ValueError("No se puede calcular el promedio de una lista vacía")
    
    # Validar que todos los elementos sean números
    for i, num in enumerate(numeros):
        if not isinstance(num, (int, float)):
            raise TypeError(f"Elemento en posición {i} no es un número: {repr(num)} (tipo: {type(num).__name__})")
    
    return sum(numeros) / len(numeros)

# Ejemplos:
print(calcular_promedio_simple([10, 20, 30]))  # 20.0
print(calcular_promedio_simple([1.5, 2.5, 3.5]))  # 2.5