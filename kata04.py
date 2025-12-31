# Kata 4: Genera una función que calcule la diferencia entre los valores de dos listas. Usa la función map().
def calcular_diferencias(lista1, lista2):
    """
    Calcula las diferencias elemento a elemento entre dos listas.
    Si las listas tienen diferente longitud, se trunca a la más corta.
    """
    # Usamos map con una función lambda para restar elementos correspondientes
    diferencias = map(lambda x, y: x - y, lista1, lista2)
    return list(diferencias)

# Ejemplo:
lista_a = [10, 20, 30]
lista_b = [1, 2, 3]
print(calcular_diferencias(lista_a, lista_b))  # [9, 18, 27]