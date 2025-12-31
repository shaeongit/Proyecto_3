# Kata 3: Escribe una función que tome una lista de palabras y una palabra objetivo como parámetros. La función debe devolver una lista con todas las palabras de la lista original que contengan la palabra objetivo.
def filtrar_palabras(palabras, objetivo):
    """
    Filtra palabras que contienen la palabra objetivo.
    
    Parámetros:
    palabras (list): Lista de palabras a filtrar
    objetivo (str): Palabra que deben contener los resultados
    
    Retorna:
    list: Palabras que contienen el objetivo
    """
    return [palabra for palabra in palabras if objetivo in palabra]

# Ejemplo:
lista = ["manzana", "pera", "manzanilla", "uva"]
print(filtrar_palabras(lista, "manz"))  # ['manzana', 'manzanilla']
