# Kata 10: Escribe una función que reciba una lista de números y calcule su promedio. Si la lista está vacía, lanza una excepción personalizada y maneja el error adecuadamente.
class ListaVaciaError(Exception):
    """Excepción personalizada para listas vacías"""
    pass

def calcular_promedio(numeros):
    """
    Calcula el promedio de una lista de números.
    
    Parámetros:
    numeros (list): Lista de números
    
    Retorna:
    float: Promedio de los números
    
    Lanza:
    ListaVaciaError: Si la lista está vacía
    """
    if not numeros:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacía")
    
    return sum(numeros) / len(numeros)

# Manejo de la excepción
try:
    promedio = calcular_promedio([])
    print(f"El promedio es: {promedio}")
except ListaVaciaError as e:
    print(f"Error: {e}")

# Ejemplo:
try:
     print(calcular_promedio([10, 20, 30]))  # 20.0
except ListaVaciaError as e:
     print(f"Error: {e}")