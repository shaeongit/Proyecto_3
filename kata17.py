# Kata 17: Crea una función que tome una lista de dígitos y devuelva el número correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa la función reduce().
from functools import reduce

def lista_a_numero(digitos):
    """
    Convierte una lista de dígitos a un número entero.
    
    Parámetros:
    digitos (list): Lista de dígitos (0-9)
    
    Retorna:
    int: Número formado por los dígitos
    
    Ejemplo:
    [5, 7, 2] -> 572
    """
    # Usamos reduce para construir el número: (acumulador * 10) + digito actual
    return reduce(lambda acc, d: acc * 10 + d, digitos, 0)

# Ejemplo:
print(lista_a_numero([5, 7, 2]))  # 572
print(lista_a_numero([1, 0, 0]))  # 100