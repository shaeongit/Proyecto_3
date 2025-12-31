# Kata 7: Genera una función que convierta una lista de tuplas a una lista de strings. Usa la función map().
def convertir_a_strings(lista_tuplas):
    """
    Convierte cada tupla en la lista a un string concatenado.
    
    Parámetros:
    lista_tuplas (list): Lista de tuplas con elementos convertibles a string
    
    Retorna:
    list: Lista de strings formados por concatenación de elementos de cada tupla
    """
    # Usamos map con una función lambda que une los elementos de cada tupla en un string
    return list(map(lambda tupla: "".join(str(elemento) for elemento in tupla), lista_tuplas))

# Ejemplo:
datos = [(1, "a"), (2, "b"), (3, "c")]
print(convertir_a_strings(datos))  # ['1a', '2b', '3c']
