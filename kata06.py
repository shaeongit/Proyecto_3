# Kata 6: Escribe una función que calcule el factorial de un número de manera recursiva.
def factorial(n):
    """
    Calcula el factorial de un número usando recursión.
    
    Parámetros:
    n (int): Número entero no negativo
    
    Retorna:
    int: Factorial de n
    
    Lanza:
    ValueError: Si n es negativo
    """
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

# Ejemplo:
print(factorial(5))  # 120
print(factorial(0))  # 1