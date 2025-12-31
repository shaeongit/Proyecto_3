# Kata 20: Para una lista con elementos de tipo integer y string, obtén una nueva lista solo con los valores int. Usa la función filter().
def filtrar_enteros(mixta):
    """
    Filtra elementos de tipo int de una lista mixta.
    
    Parámetros:
    mixta (list): Lista con elementos de diferentes tipos
    
    Retorna:
    list: Lista con solo los elementos que son enteros
    """
    # Usamos filter con una función lambda que verifica si el elemento es int
    return list(filter(lambda x: isinstance(x, int), mixta))

# Ejemplo:
lista_mixta = [1, "dos", 3, 4.5, "cinco", 6, "8"]
enteros = filtrar_enteros(lista_mixta)
print(enteros)  # [1, 3, 6]